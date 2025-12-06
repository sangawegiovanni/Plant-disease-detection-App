import streamlit as st
from PIL import Image
import torch
from torchvision import transforms, models
import json


device = torch.device("cuda" if torch.cuda.is_available() else "cpu")


with open("classes.json", "r") as f:
    classes = json.load(f)

num_classes = 38  
model = models.resnet18(weights=None)  
in_features = model.fc.in_features
model.fc = torch.nn.Linear(in_features, num_classes)


model.load_state_dict(torch.load("finetuned_resnet.pth", map_location=device))
model = model.to(device)
model.eval()



st.title("Plant Disease Detection")
st.write("Upload a leaf image and the model will predict the disease.")

uploaded_file = st.file_uploader("Choose an image...", type=None)

if uploaded_file is not None:
  
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", use_column_width=None)

 
    transform = transforms.Compose([
        transforms.Resize((224,224)),
        transforms.ToTensor(),
        transforms.Normalize((0.485,0.456,0.406),
                             (0.229,0.224,0.225))
    ])
    input_tensor = transform(image).unsqueeze(0).to(device) 
    with torch.no_grad():
        outputs = model(input_tensor)
        _, predicted = torch.max(outputs, 1)
        label = classes[predicted.item()]
        probabilities=torch.softmax(outputs,dim=1)
        predicted_class=torch.argmax(probabilities,dim=1).item()   
        confidence=probabilities[0][predicted_class].item() * 100

    
    

    st.write(f"**Predicted Disease:** {label}  || Confidence",confidence )