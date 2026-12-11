# 🚀 Property Hub - Setup & Run Guide (Beginner)

Follow these simple steps to get the **Property Hub** real estate management system up and running on a new computer.

## 1. Prerequisites
Before starting, ensure you have **Python** installed on your system. 
- Download it from: [python.org](https://www.python.org/downloads/)
- During installation, make sure to check the box: **"Add Python to PATH"**.

---

## 2. Installation Steps

### Step 1: Open Terminal
Open your Command Prompt (CMD), PowerShell, or Terminal and navigate to the project folder:
```bash
cd "path/to/Real state managment"
```

### Step 2: Create a Virtual Environment (Recommended)
This keeps the project dependencies isolated from your system.
```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment
- **Windows**:
  ```bash
  .\venv\Scripts\activate
  ```
- **macOS/Linux**:
  ```bash
  source venv/bin/activate
  ```

### Step 4: Install Dependencies
Install all required libraries using the provided requirements file:
```bash
pip install -r requirements.txt
```

---

## 3. Launch the Application

Once the installation is complete, run the following command to start the server:
```bash
python run.py
```

### 🌍 Accessing the App:
- Open your web browser and go to: **`http://127.0.0.1:5000`**

---

## 4. Admin Credentials
To access the Admin Dashboard, use the following credentials:
- **URL**: `http://127.0.0.1:5000/auth/login`
- **Email**: `admin@gmail.com`
- **Password**: `Admin@123`

---

## 🛠 Troubleshooting
- **Port already in use**: If you get an error saying port 5000 is in use, you can change the port in `run.py` or close the other application.
- **Database**: The system uses **SQLite** by default (stored in `instance/real_estate.db`), so no external database setup is required for the first run.
