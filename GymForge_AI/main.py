import streamlit as st
import base64
import os
import time
import pandas as pd
from dotenv import load_dotenv
from groq import Groq
from services.coaching.llm import LLMCoach
from services.coaching.tts import TextToSpeech
from services.coaching.voice_pipeline import VoicePipeline, autoplay_audio
from services.auth.login_wall import render_login_wall
from services.state.session_default import initial_session_default
from services.config.workout_config import EXERCISE_OPTIONS
from services.ui.style_loader import load_css,inject_local_font,inject_webrtc_styles
from services.persistence.exercise_repository import init_db
from streamlit_webrtc import webrtc_streamer,WebRtcMode
from services.vision.exercise_video_processor import VideoProcessorClass
from services.tracking.metrics import sync_metrics_update
from services.persistence.exercise_repository import get_users_exercises


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    st.set_page_config(
        page_icon = "🏋️",
        page_title = "AI Powered Real-time GYM Trainer",
        initial_sidebar_state="expanded",
        layout="centered"
    )
    load_css(os.path.join(BASE_DIR,"static","style.css"))
    inject_local_font(os.path.join(BASE_DIR,"static","AdobeClean.otf"),"AdobeClean")
    
    init_db()
    
    if not render_login_wall():
        return
    
    initial_session_default()
    load_dotenv()
    
    if "voice_pipeline" not in st.session_state:
        try:
            api_key = os.environ.get("GROQ_API_KEY","")
            
            if not api_key and hasattr(st,"secrets") and "GROQ_API_KEY" in st.secrets:
                api_key = st.secrets["GROQ_API_KEY"]
                
            groq_client = Groq(api_key=api_key)
            llm_coach = LLMCoach(groq_client)
            tts = TextToSpeech()
            st.session_state.voice_pipeline = VoicePipeline(llm_coach,tts)
        except Exception as e:
            st.session_state.voice_pipeline = None
            
            
    workout_started = st.session_state.get("workout_started",False)
    with st.sidebar:
        st.title("🏋️Your AI Trainer")
        if st.session_state.username:
            st.caption(f"👤Login as {st.session_state.username}")
        
        
        st.divider()
        
        st.subheader("Workout Plan")
        
        if not workout_started:
            plan_exercise=st.selectbox("Exercise",options=EXERCISE_OPTIONS,key="plan_exercise")
            plan_sets=st.number_input("Sets",min_value=0,max_value=50,step=1,key="plan_sets")
        
            plan_reps=st.number_input("Reps per sec",min_value=0,max_value=50,step=1,key="plan_reps")
            
            st.markdown("")
            
            start_session_button = st.button("Start Workout",key="start_session_button")   
            
            if start_session_button:
                st.session_state.exercise_type = plan_exercise
                st.session_state.target_sets = int(plan_sets)
                st.session_state.reps_per_set = int(plan_reps)
                st.session_state.reps = 0
                st.session_state.workout_started= True
                st.session_state.set_cycle_started_at = time.time()
                st.session_state.last_saved_sets_completed = 0
                
                if st.session_state.voice_pipeline:
                    result = st.session_state.voice_pipeline.process_event(
                        event = "workout_started",
                        exercise=plan_exercise,
                        metrics={}
                    )
                    
                    if result:
                        st.session_state.audio_to_play,st.session_state.coach_feedback = result
                    
                    
                st.session_state.last_notified_sets_completed = 0
                st.session_state.last_notified_workout_complete = False
                st.rerun()
        else:
            exercise =st.session_state.get("exercise_type")
            sets = st.session_state.get("target_sets")
            reps = st.session_state.get("reps_per_set")
            
            st.info(f"**{exercise}** -- {sets} Sets/{reps} Reps")
            
            end_session_button = st.button("End Workout",key = "end_session_button")
            
            if end_session_button:
                st.session_state.workout_started = False
                
                if st.session_state.voice_pipeline:
                    result = st.session_state.voice_pipeline.process_event(
                        event = "workout_completed",
                        exercise=exercise,
                        metrics={}
                    )
                    
                    if result:
                        st.session_state.audio_to_play,st.session_state.coach_feedback = result

                st.rerun()
                
                
        if workout_started:
            st.divider()
            
            exercise = st.session_state.get("exercise_type")
            total_reps = st.session_state.get("reps")
            current_set_reps = st.session_state.get("current_set_reps")
            reps_per_set = st.session_state.get("reps_per_set")
            sets_completed = st.session_state.get("sets_completed")
            target_sets = st.session_state.get("target_sets")
            
            
            st.subheader("Progress")
            
            st.metric("Total Reps",f"{total_reps}")
            st.metric(" Current Set Reps",f"{current_set_reps}/{reps_per_set}")
            st.metric("Sets Completed",f"{sets_completed}/{target_sets}")
            
            st.divider() 
            
            if exercise == "Squats":
                st.subheader("Squat Metrics")
                st.metric("Knee Angle",f"{st.session_state.knee_angle}°")
                st.metric("Back Angle",f"{st.session_state.back_angle}°")
                st.metric("Depth Status",st.session_state.depth_status)
                
            elif exercise == "Push-ups":
                st.subheader("Push-up Metrics")
                st.metric("Elbow Angle",f"{st.session_state.elbow_angle}°")
                st.metric("Body Alignment",st.session_state.body_alignment)
                st.metric("Hip Position",st.session_state.hip_status)
                
            elif exercise == "Biceps Curls (Dumbbell)":
                st.subheader("Curl Metrics")
                st.metric("Elbow Angle",f"{st.session_state.elbow_angle}°")
                st.metric("Shoulder Stability",st.session_state.shoulder_status)
                st.metric("Swing Detection",st.session_state.swing_status)
                
            elif exercise == "Shoulder Press":
                st.subheader("Shoulder Press Metrics")
                st.metric("Elbow Angle",f"{st.session_state.elbow_angle}°")
                st.metric("Arm Extension",st.session_state.extension_status)
                st.metric("Back Arch",st.session_state.back_arch_status)
                
            elif exercise == "Lunges":
                st.subheader("Lunge Metrics")
                st.metric("Front Knee Angle", f"{st.session_state.front_knee_angle}°")
                st.metric("Torso Angle",st.session_state.torso_angle)
                st.metric("Balance Status",st.session_state.balance_status)
                
                
    st.title("AI Powered Real-time GYM Trainer")
    st.markdown("#### Real-time pose detection with proactive  AI voice Coaching")
    
    if st.session_state.get("audio_to_play"):
        autoplay_audio(st.session_state.audio_to_play)
        
    if st.session_state.get("coach_feedback"):
        st.markdown("")
        st.success(f"🤖**Coach:**{st.session_state.coach_feedback}")
        
    if not workout_started:
        def img_to_base64(rel_path):
            full_path = os.path.join(BASE_DIR, rel_path)
            if not os.path.exists(full_path):
                return ""
            with open(full_path, "rb") as f:
                return base64.b64encode(f.read()).decode("utf-8")

        exercises = [
            {"name": "Squats", "img": "static/exercises/squats.png"},
            {"name": "Push-ups", "img": "static/exercises/pushups.png"},
            {"name": "Biceps Curls (Dumbbell)", "img": "static/exercises/biceps_curls.png"},
            {"name": "Shoulder Press", "img": "static/exercises/shoulder_press.png"},
            {"name": "Lunges", "img": "static/exercises/lunges.png"},
        ]

        st.markdown("")
        with st.container(border=True):
            st.markdown(
                '<div style="color:#E5E7EB;font-size:0.95rem;font-weight:600;margin-bottom:8px;">Available Exercises</div>',
                unsafe_allow_html=True,
            )

            cols = st.columns(5, gap="small")
            for idx, ex in enumerate(exercises):
                is_active = ex["name"].lower() == plan_exercise.lower()
                border_style = "2px solid #C7F36B" if is_active else "1px solid #2E323B"
                bg_style = "#1E2420" if is_active else "#181A20"
                label_color = "#C7F36B" if is_active else "#E5E7EB"
                b64 = img_to_base64(ex["img"])

                img_tag = (
                    f'<img src="data:image/png;base64,{b64}" '
                    f'style="width:100%;height:110px;object-fit:contain;border-radius:6px;display:block;margin:0 auto;" />'
                    if b64
                    else '<div style="height:110px;display:flex;align-items:center;justify-content:center;color:#6B7280;font-size:0.75rem;">Missing</div>'
                )

                with cols[idx]:
                    st.markdown(
                        f'<div style="background:{bg_style};border:{border_style};border-radius:10px;'
                        f'padding:10px 6px;text-align:center;min-height:155px;'
                        f'display:flex;flex-direction:column;justify-content:space-between;">'
                        f'{img_tag}'
                        f'<div style="color:{label_color};font-size:0.78rem;font-weight:600;margin-top:8px;line-height:1.2;">{ex["name"]}</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )

            st.markdown(
                '<p style="font-size:0.9rem;color:#9CA3AF;margin:14px 0 4px 0;text-align:center;line-height:1.5;">'
                'Choose your exercise, sets and reps in the sidebar,<br>'
                'then click <strong style="color:#E5E7EB;">Start Workout</strong> to activate the camera and AI Trainer'
                '</p>',
                unsafe_allow_html=True,
            )

    else:
        context = webrtc_streamer(
        key="exercise_analysis",
        mode=WebRtcMode.SENDRECV,
        video_processor_factory=VideoProcessorClass,
        rtc_configuration={
            "iceServers": [
                {"urls": ["stun:stun.l.google.com:19302"]},
                {"urls": ["stun:stun1.l.google.com:19302"]},
            ]
        },
        media_stream_constraints={
            "video": {"width": 640, "height": 360, "frameRate": 24},
            "audio": False,
        },
        async_processing=True,
    )

    


        
        sync_metrics_update(context)
        if context.state.playing:
            time.sleep(0.25)
            st.rerun()
            
        inject_webrtc_styles()

    st.divider()

    st.markdown("#### Workout History")
    
    user_id = st.session_state.get("user_id",0)
    
    if isinstance(user_id,int):
        history_rows = get_users_exercises(user_id)
        
        arr  = [
            {
                "Exercise":row['exercise_name'],
                "Reps":row['reps'],
                "Sets":row['sets'],
                "Time (sec)":row['time'],
                "Date":row['created_at']
            }
            for row in history_rows
        ]
        df = pd.DataFrame(arr)
        
        if not df.empty:
            df["Date"] = pd.to_datetime(df["Date"]).dt.date
            agg_df = df.groupby(["Exercise","Date"]).agg({
                "Reps":"sum",
                "Sets":"sum",
                "Time (sec)":"sum"
            }).reset_index()
            agg_df.index +=1
            st.table(agg_df,border="horizontal")
        else:
            st.info("No workout history found")
        
if __name__=="__main__":
    main()