# CTG Fetal Health Classifier 👶🏥

This repository contains a Machine Learning-powered web application that classifies fetal health status using Cardiotocography (CTG) data. By leveraging advanced classification models, the application categorizes fetal health into three distinct classes: **Normal**, **Suspect**, or **Pathological**, assisting medical professionals in early risk detection.

The application is built with Python and features an interactive web interface powered by **Streamlit**.

---

## 🚀 Features
- **Interactive UI:** Input patient CTG metrics dynamically using sliders and numeric inputs.
- **Instant Predictions:** Predict fetal health status instantly based on trained ML models.
- **Data-Driven Insights:** Get visual probability breakdowns or classifications.
- **User-Friendly Deployment:** Easily runnable locally or deployable to the Streamlit Community Cloud.

---

## 🛠️ Tech Stack & Prerequisites
- **Language:** Python 3.8+
- **Libraries:** Streamlit, Scikit-Learn, Pandas, NumPy, Joblib/Pickle (for model loading).

---

## 📦 Installation & Setup

Follow these steps to set up and run the repository on your local machine:

### 1. Clone the Repository
```bash
git clone [https://github.com/HafsaJavedPak/ctg-fetal-classifier.git](https://github.com/HafsaJavedPak/ctg-fetal-classifier.git)
cd ctg-fetal-classifier

```

### 2. Create a Virtual Environment (Recommended)

Creating an isolated environment ensures that dependencies don't conflict with other Python projects.

*On Windows:*

```bash
python -m venv venv
venv\Scripts\activate

```

*On macOS/Linux:*

```bash
python3 -m venv venv
source venv/bin/activate

```

### 3. Install Dependencies

Make sure you have a `requirements.txt` file in your repository. Install the required libraries using pip:

```bash
pip install -r requirements.txt

```

*(Note: If you don't have a `requirements.txt` yet, make sure to install at least `streamlit`, `scikit-learn`, `pandas`, and `numpy` via `pip install streamlit scikit-learn pandas numpy`)*

---

## 💻 How to Run on Streamlit

Once the installation is complete and your environment is active, you can launch the interactive Streamlit application.

1. Locate your main Python file (typically named `app.py`, `main.py`, or `streamlit_app.py`).
2. Run the following command in your terminal (replace `app.py` with your file's actual name):

```bash
streamlit run app.py

```

3. **Access the App:** After executing the command, Streamlit will spin up a local development server. Your default web browser should open automatically. If it doesn't, navigate manually to the URL provided in your terminal:
* **Local URL:** `http://localhost:8501`


---

## ☁️ How to Run on Streamlit Cloud

If you want to host your app online so anyone can access it via a web link, you can deploy it for free using **Streamlit Community Cloud**.

### Prerequisites
1. Ensure your repository is **public** on GitHub.
2. Make sure `requirements.txt` is present in the root directory and lists all required dependencies (e.g., `streamlit`, `scikit-learn`, `pandas`).
3. Ensure any model files (`.pkl` or `.joblib`) are pushed to the repository (if they are too large, consider using Git LFS).

### Step-by-Step Deployment
1. Go to [share.streamlit.io](https://share.streamlit.io/) and log in using your **GitHub account**.
2. Click on the **"New app"** button in the top right corner.
3. Fill in your repository details:
   - **Repository:** `HafsaJavedPak/ctg-fetal-classifier`
   - **Branch:** `main` (or your default branch name)
   - **Main file path:** `app.py` (change this if your file has a different name)
4. Click **"Deploy!"**

Streamlit will automatically spin up a container, install your dependencies from `requirements.txt`, and launch your app. Within a couple of minutes, your CTG Fetal Health Classifier will be live on a custom URL!

---

## 📂 Project Structure

```text
├── ctg-fetal-classifier/
│   ├── models/                  # Saved machine learning models (.pkl or .joblib)
│   ├── data/                    # Dataset files (e.g., fetal_health.csv)
│   ├── app.py                   # Main Streamlit application file
│   ├── notebooks/               # Jupyter notebooks for data analysis & training (optional)
│   ├── requirements.txt         # List of Python dependencies
│   └── README.md                # Project documentation

```

---

## 🤝 Contributing

Contributions are welcome! If you have suggestions for improvement, model fine-tuning, or new UI features, feel free to open an issue or submit a pull request.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.

```

### 💡 Tips for Customization before you commit:
1. **Main Script Name:** If your main Streamlit entry file is named something other than `app.py` (like `main.py` or `fetal_health_app.py`), remember to update the code block under the **"How to Run on Streamlit"** section.
2. **Requirements file:** If you haven't generated a `requirements.txt` yet, run this command in your terminal with your environment active to automatically create it for your repository:
   ```bash
   pip freeze > requirements.txt

```
