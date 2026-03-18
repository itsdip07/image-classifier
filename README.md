\#  Universal Image Classifier



A deep learning web application that can classify images using AI.



\---



\##  Features



\*  Upload any image

\*  AI-based image classification

\*  Top 5 predictions

\*  Confidence percentage

\*  Prediction graph visualization

\*  Fast and interactive UI



\---



\##  Tech Stack



\* Python

\* TensorFlow (MobileNetV2 - pretrained)

\* Streamlit

\* NumPy

\* Pillow

\* Matplotlib



\---



\## 📂 Project Structure



image-classifier/

│── app.py

│── requirements.txt

│── README.md

│── .gitignore



\---



\##  Run Locally



\### 1. Clone the repository



git clone https://github.com/itsdip07/image-classifier.git

cd image-classifier



\### 2. Create virtual environment



python -m venv venv

venv\\Scripts\\activate



\### 3. Install dependencies



pip install -r requirements.txt



\### 4. Run the app



streamlit run app.py



\---



\##  Demo



Upload any image and get AI predictions with confidence scores and graph visualization.



\---



\##  How It Works



\* Uses a pretrained MobileNetV2 model trained on ImageNet

\* Processes uploaded image

\* Predicts top 5 classes with probabilities

\* Displays results with UI and graph



\---



\## ⚠️ Limitations



\* Model is trained on ImageNet (1000 classes)

\* May not recognize very specific/custom objects



\---



\##  Future Improvements



\* Add custom trained model (hybrid AI)

\* Improve UI design

\* Deploy on cloud (Streamlit Cloud)

\* Add real-time webcam detection



\---



\## 👨‍💻 Author



&#x20;    DIPAYAN MAITI

\---



\## ⭐ If you like this project



Give it a star ⭐ on GitHub!



