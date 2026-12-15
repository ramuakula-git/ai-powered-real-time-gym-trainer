
import torch

class GPUManager:

    def __init__(self):
        self.device = torch.device(
            "cuda" if torch.cuda.is_available() else "cpu"
        )

        print("GymForge AI Device:", self.device)

        if self.device.type == "cuda":
            print("GPU:", torch.cuda.get_device_name(0))

    def get_device(self):
        return self.device


gpu_manager = GPUManager()
