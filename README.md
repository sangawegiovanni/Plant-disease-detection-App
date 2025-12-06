
```markdown
# Plant Disease Detection App

This is a **Streamlit app** for detecting plant diseases from leaf images using a **PyTorch ResNet-based model**.  

Users can upload a leaf image, and the app predicts the disease.  

---

## **Features**

- Upload a leaf image (jpg, png, jpeg)  
- Preprocess image for ResNet  
- Predict plant disease using a trained PyTorch model  
- Display predicted disease  
- Works on CPU or GPU  

---

## **Folder Structure**

```

PLANT-DISEASE-DETECTION-APP/
│
├── app.py                  # Streamlit interface
├── plant_disease_model.pth # Trained PyTorch model
├── classes.json            # Class labels for predictions
├── requirements.txt        # Python dependencies
└── README.md               # This file

````

---

## **Installation**

1. Clone the repository:

```bash
git clone <repo-url>
cd PLANT-DISEASE-DETECTION-APP
````

2. Create a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## **Run the App**

```bash
streamlit run app.py
```

* The app will open at `http://localhost:8501`
* Upload a leaf image to get predictions

---

## **Notes**

* Ensure `classes.json` and `plant_disease_model.pth` are in the same folder as `app.py`
* Preprocessing must match the model’s training
* Supports CPU and GPU

---

## **Deployment**

* You can deploy this app using **Streamlit Cloud** or **ngrok**
* Make sure all dependencies are included in `requirements.txt`

