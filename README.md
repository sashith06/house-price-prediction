# House Price Predictor

A full-stack web application that predicts house prices using machine learning. Built with Flask backend and React frontend.

## 🏗️ Project Structure

```
house-price-predictor/
├── backend/
│   ├── app.py                 # Flask API server
│   ├── train_model.py         # ML model training script
│   ├── house_data.csv         # Training dataset
│   ├── requirements.txt       # Python dependencies
│   ├── house_price_model.pkl  # Trained ML model (generated)
│   └── preprocessor.pkl       # Data preprocessor (generated)
├── frontend/
│   ├── src/
│   │   ├── App.js            # Main React component
│   │   ├── App.css           # Styling
│   │   └── index.js          # React entry point
│   ├── public/
│   │   └── index.html        # HTML template
│   ├── package.json          # Node.js dependencies
│   └── README.md             # React app info
└── README.md                 # This file
```

## 🚀 Quick Start Guide

### Prerequisites

Make sure you have the following installed on your machine:

- **Python 3.8+** ([Download here](https://www.python.org/downloads/))
- **Node.js 16+** ([Download here](https://nodejs.org/))
- **npm** (comes with Node.js)
- **Git** ([Download here](https://git-scm.com/))

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd house-price-predictor
```

### 2. Backend Setup (Python/Flask)

#### Navigate to backend directory
```bash
cd backend
```

#### Create and activate virtual environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### Install Python dependencies
```bash
pip install -r requirements.txt
```

#### Train the model (if .pkl files don't exist)
```bash
python train_model.py
```

#### Start the Flask server
```bash
python app.py
```

✅ Backend should now be running at: `http://localhost:5000`

### 3. Frontend Setup (React)

Open a **new terminal** and navigate to frontend directory:

```bash
cd frontend
```

#### Install Node.js dependencies
```bash
npm install
```

#### Start the React development server
```bash
npm start
```

✅ Frontend should now be running at: `http://localhost:3000`

## 🌐 Usage

1. Open your browser and go to `http://localhost:3000`
2. Fill in the house details form:
   - Location
   - Number of bedrooms
   - Number of bathrooms
   - Area in square feet
   - House age
3. Click "Predict Price" to get the estimated house price

## 🔧 API Endpoints

### Backend API (`http://localhost:5000`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET    | `/`      | Health check |
| POST   | `/predict` | Predict house price |

### Predict Request Body Example:
```json
{
  "location": "Downtown",
  "bedrooms": 3,
  "bathrooms": 2,
  "area_sqft": 1500,
  "house_age": 5
}
```

## 🛠️ Development

### Backend Development

- The Flask app runs in debug mode for development
- Any changes to Python files will automatically restart the server
- API runs on port 5000

### Frontend Development

- React app runs in development mode with hot reloading
- Any changes to React components will automatically refresh the browser
- Frontend runs on port 3000

## 📦 Dependencies

### Backend (Python)
- Flask - Web framework
- Flask-CORS - Cross-origin requests
- scikit-learn - Machine learning
- pandas - Data manipulation
- joblib - Model serialization
- numpy - Numerical computing

### Frontend (React)
- React - UI library
- React DOM - React rendering
- React Scripts - Build tools
- Web Vitals - Performance monitoring

## 🔄 Running Both Servers

You need to run both backend and frontend servers simultaneously:

1. **Terminal 1** (Backend):
```bash
cd backend
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux
python app.py
```

2. **Terminal 2** (Frontend):
```bash
cd frontend
npm start
```

## ❗ Troubleshooting

### Common Issues

1. **Port already in use**
   - Backend: Change port in `app.py` → `app.run(port=5001)`
   - Frontend: Set `PORT=3001` environment variable

2. **CORS errors**
   - Ensure Flask-CORS is installed and configured in `app.py`

3. **Module not found errors**
   - Activate virtual environment: `venv\Scripts\activate`
   - Install dependencies: `pip install -r requirements.txt`

4. **Model files missing**
   - Run: `python train_model.py` to generate `.pkl` files

5. **npm install fails**
   - Delete `node_modules` folder and `package-lock.json`
   - Run `npm install` again

### Environment Variables

Create a `.env` file in the root directory if needed:
```env
FLASK_ENV=development
REACT_APP_API_URL=http://localhost:5000
```

## 🚀 Production Deployment

For production deployment, consider:

1. **Backend**: Use Gunicorn or uWSGI
2. **Frontend**: Build with `npm run build` and serve static files
3. **Hosting**: Heroku, Railway, Vercel, or AWS

### Build for Production

```bash
# Frontend
cd frontend
npm run build

# Backend
cd backend
pip install gunicorn
gunicorn app:app
```

## 📝 Notes

- Make sure both servers are running for the full application to work
- The backend serves the ML model predictions
- The frontend provides the user interface
- Data is processed in real-time without storing user inputs

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).