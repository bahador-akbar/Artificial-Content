# Smart Resume Builder (Persian Dataset, TensorFlow) This project is a *complete AI-powered resume builder that trains a model on a Persian-language dataset to generate structured and high-quality resumes. It includes data preprocessing, model training, and local deployment using TensorFlow — no external API dependencies. --- ## 🚀 Features - Persian Dataset Support – Works natively with right-to-left text. - End-to-End Workflow – From dataset to trained model and final output. - LSTM Neural Network – Optimized for text generation. - Local Execution – Fully functional offline, without any third-party APIs. - Export Formats* – Generates resumes in `.txt` or `.pdf` format. --- ## 📂 Project Structure 

📦 Smart-Resume-Builder ┣ 📂 dataset # Persian resume dataset ┣ 📂 preprocessing # Scripts for data cleaning & preparation ┣ 📂 model # LSTM model training and saving ┣ 📂 output # Generated resumes ┣ 📜 main.py # Main execution file ┣ 📜 requirements.txt # Python dependencies ┗ 📜 README.md # Project documentation

--- ## ⚙️ Installation ```bash # 1. Clone the repository git clone https://github.com/your-username/Smart-Resume-Builder.git cd Smart-Resume-Builder # 2. Install dependencies pip install -r requirements.txt # 3. Run the project python main.py 

📊 Dataset

The dataset is in Persian, containing structured resume information such as:

Personal information

Education

Skills

Work experience

Note: Due to privacy reasons, a sample dataset is included. Replace it with your own real dataset for production.

🧠 Model

The model uses:

TensorFlow for deep learning

LSTM layers for sequential text generation

Tokenizer for Persian text preprocessing

📜 License

This project is licensed under the MIT License — feel free to use and modify it.

👨‍💻 Author

Developed by Akbar Bahador – AI & Web Development Enthusiast