import torch
from torch import nn
from torchvision.transforms import ToTensor
from torchvision.models import efficientnet_b5



device = "cuda" if torch.cuda.is_available() else "cpu"

model = efficientnet_b5()
model.classifier[1] = nn.Linear(in_features=2048, out_features=100)
model.features[0][0] = nn.Conv2d(in_channels=3, out_channels=48, kernel_size=(1,1), stride=1, padding=0)

state_dict = torch.load('model_weights.pth', weights_only=True)

model.load_state_dict(state_dict)


model.load_state_dict(torch.load(r"app.py\vision_model_weights.pt",  map_location=torch.device(device))) 
# Trained the Model in Google Collab and saved the Weights


def predict(x: torch.tensor) -> int:
    x = ToTensor()(x)
    x = x.unsqueeze(0)
    with torch.inference_mode():
       y_pred = model(x).argmax(dim=1)
       return y_pred