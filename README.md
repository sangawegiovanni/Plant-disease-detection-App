
---

# Plant Disease Detection App 🌱🖼️

A deep learning application to detect plant leaf diseases using PyTorch and a pretrained ResNet model. The app allows users to upload a leaf image, and it predicts the disease class with confidence. Built with Streamlit for an interactive interface.

---

## Features

* Detects 38 different plant diseases.
* Uses a fine-tuned ResNet18 model for high accuracy.
* Simple web interface for uploading leaf images.
* Displays prediction confidence along with the predicted disease.
* Fully compatible for local and cloud deployment.

---

## Demo

![Demo Image](demo.png)

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Plant-disease-detection-App.git
cd Plant-disease-detection-App
```

2. Create a virtual environment (recommended):

```bash
python -m venv myenv
source myenv/bin/activate  # Linux / macOS
myenv\Scripts\activate     # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Ensure you have your model and classes file in the root directory:

```
finetuned_resnet.pth
classes.json
```

---

## Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

* Upload a leaf image through the interface.
* View the predicted disease and confidence.

---

## Project Structure

```
Plant-disease-detection-App/
├─ app.py              # Main Streamlit app
├─ finetuned_resnet.pth # Pretrained PyTorch model
├─ classes.json        # Mapping of class indices to disease names
├─ requirements.txt    # Python dependencies
├─ README.md           # Project documentation
└─ images/             # Optional folder for demo images
```

---

## Model Training

* Fine-tuned ResNet18 using a plant leaf dataset.
* Applied data augmentations: rotation, flips, and normalization.
* Loss function: CrossEntropyLoss
* Optimizer: Adam

---

## Deployment

* Works locally using Streamlit.
* Can be hosted online via **Hugging Face Spaces** or **ngrok** for public access.

---

## Credits

* Dataset: [New Plant Diseases Dataset](https://www.kaggle.com/vipoooool/new-plant-diseases-dataset)
* Libraries: PyTorch, torchvision, Streamlit, PIL

---

## License

MIT License – feel free to use and modify for personal and research projects.

---

If you want, I can also **write a shorter, more visually appealing version with badges and sections for GitHub**, which makes it look more professional for your repo homepage.

Do you want me to do that?
