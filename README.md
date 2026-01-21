# 🏋️ AI Gym Assistant - Full Stack Fitness Application

A comprehensive AI-powered fitness tracking application with real-time workout monitoring, personalized diet planning, intelligent chatbot, and advanced analytics.

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.11+-green.svg)
![React](https://img.shields.io/badge/react-18.0+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

---

## 🌟 Features

### 🤖 AI-Powered Features
- **Real-time Workout Tracking** - Track exercises with AI form analysis
- **AI Diet Planner** - Generate personalized meal plans
- **Intelligent Chatbot** - Get fitness advice and answers
- **Predictive Analytics** - Habit prediction and performance insights
- **Form Analysis** - Real-time posture correction (MediaPipe integration)

### 💪 Core Functionality
- **User Authentication** - Secure JWT-based authentication
- **Workout Management** - Start, track, and end workouts with exercise logging
- **Diet Tracking** - Log meals, track macros, and monitor daily nutrition
- **Analytics Dashboard** - Visualize progress with interactive charts
- **Profile Management** - BMI calculator, TDEE calculator, goal tracking

### 📊 Data & Analytics
- Weekly workout statistics
- Calorie tracking and trends
- Exercise distribution analysis
- Body composition tracking
- Habit scoring and predictions

---

## 🏗️ Tech Stack

### Backend
- **Framework:** FastAPI (Python 3.11+)
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Authentication:** JWT (JSON Web Tokens)
- **AI Integration:** OpenAI GPT API
- **Computer Vision:** MediaPipe (Pose Detection)
- **API Documentation:** Swagger/OpenAPI

### Frontend
- **Framework:** React 18 + Vite
- **Routing:** React Router v6
- **Styling:** Tailwind CSS
- **Charts:** Recharts
- **Icons:** Heroicons
- **HTTP Client:** Axios

---

## 📁 Project Structure

```
   ai-gym-assistant/
   │
   ├── backend/                      # FastAPI Backend
   │   ├── app/
   │   │   ├── api/                  # API Endpoints (35+ routes)
   │   │   │   ├── auth.py           # Authentication
   │   │   │   ├── users.py          # User management
   │   │   │   ├── workouts.py       # Workout tracking
   │   │   │   ├── diet.py           # Diet planning
   │   │   │   ├── chat.py           # AI chatbot
   │   │   │   ├── analytics.py      # Analytics & predictions
   │   │   │   └── iot.py            # IoT endpoints
   │   │   │
   │   │   ├── models/               # Database models (7 tables)
   │   │   ├── schemas/              # Pydantic schemas
   │   │   ├── ai/                   # AI modules
   │   │   ├── utils/                # Utilities (security, calculations)
   │   │   ├── database/             # Database configuration
   │   │   └── main.py               # FastAPI app
   │   │
   │   ├── scripts/                  # Setup scripts
   │   ├── requirements.txt          # Python dependencies
   │   └── .env                      # Environment variables
   │
   ├── frontend/                     # React Frontend
   │   ├── src/
   │   │   ├── pages/                # 9 main pages
   │   │   │   ├── Login.jsx
   │   │   │   ├── Register.jsx
   │   │   │   ├── Dashboard.jsx
   │   │   │   ├── LiveWorkout.jsx
   │   │   │   ├── WorkoutHistory.jsx
   │   │   │   ├── DietPlanner.jsx
   │   │   │   ├── ChatBuddy.jsx
   │   │   │   ├── Analytics.jsx
   │   │   │   └── Profile.jsx
   │   │   │
   │   │   ├── components/           # Reusable components
   │   │   ├── services/             # API services (6 files)
   │   │   ├── contexts/             # React contexts
   │   │   └── App.jsx               # Main app
   │   │
   │   ├── package.json              # NPM dependencies
   │   └── .env                      # Environment variables
   │
   ├── README.md                     # This file
   ├── LICENSE                       # MIT License
   └── .gitignore                    # Git ignore rules
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11 or higher
- Node.js 16+ and npm
- PostgreSQL 12+
- Git

### 1. Clone the Repository
```bash
   git clone https://github.com/Soumyadeeps006/ai-gym-assistant.git
   cd ai-gym-assistant
```

### 2. Backend Setup

```bash
   # Navigate to backend
   cd backend

   # Create virtual environment
   python -m venv venv

   # Activate virtual environment
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate

   # Install dependencies
   pip install -r requirements.txt

   # Create .env file
   cp .env.example .env

   # Edit .env and add your configuration:
   # DATABASE_URL=postgresql://postgres:password@localhost:5432/ai_gym_db
   # SECRET_KEY=your-secret-key-here
   # OPENAI_API_KEY=your-openai-key (optional)

   # Initialize database
   python scripts/setup_complete.py

   # Seed test data
   python scripts/seed_data.py

   # Start backend server
   uvicorn app.main:app --reload
```

Backend will run on: **http://localhost:8000**
API Docs: **http://localhost:8000/docs**

### 3. Frontend Setup

```bash
   # Open new terminal and navigate to frontend
   cd frontend

   # Install dependencies
   npm install

   # Create .env file
   cp .env.example .env

   # Edit .env:
   # VITE_API_URL=http://localhost:8000/api

   # Start development server
   npm run dev
```

Frontend will run on: **http://localhost:5173**

---

## 👤 Test Accounts

The application comes with pre-seeded test accounts:

| Email | Password | Role |
|-------|----------|------|
| demo@gym.com | demo123 | User |
| john@gym.com | john123 | User |
| sarah@gym.com | sarah123 | User |
| admin@gym.com | admin123 | Admin |

---

## 📚 API Documentation

### Authentication Endpoints
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user
- `POST /api/auth/logout` - Logout user

### Workout Endpoints
- `POST /api/workouts/start` - Start new workout
- `POST /api/workouts/{id}/end` - End workout
- `POST /api/workouts/{id}/exercises` - Add exercise to workout
- `GET /api/workouts/history` - Get workout history
- `GET /api/workouts/{id}` - Get workout details
- `DELETE /api/workouts/{id}` - Delete workout

### Diet Endpoints
- `POST /api/diet/generate-plan` - Generate personalized diet plan
- `GET /api/diet/current-plan` - Get current diet plan
- `POST /api/diet/log-meal` - Log a meal
- `GET /api/diet/meal-logs` - Get meal logs
- `GET /api/diet/daily-summary` - Get daily nutrition summary

### Chat Endpoints
- `POST /api/chat/send-message` - Send message to AI
- `GET /api/chat/history` - Get chat history

### Analytics Endpoints
- `GET /api/analytics/weekly` - Get weekly statistics
- `GET /api/analytics/prediction` - Get habit predictions
- `GET /api/analytics/user-stats` - Get user statistics

Full API documentation available at: `http://localhost:8000/docs`

---

## 🗄️ Database Schema

### Tables
1. **users** - User accounts and profiles
2. **workout_sessions** - Workout tracking
3. **exercises** - Exercise details per workout
4. **diet_plans** - AI-generated diet plans
5. **meal_logs** - Daily meal tracking
6. **chat_messages** - AI chat history
7. **user_analytics** - Performance analytics

---

## 🔧 Configuration

### Backend Environment Variables (.env)
```env
   DATABASE_URL=postgresql://postgres:password@localhost:5432/ai_gym_db
   SECRET_KEY=your-secret-key-change-in-production
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=10080
   OPENAI_API_KEY=your-openai-key-optional
```

### Frontend Environment Variables (.env)
```env
   VITE_API_URL=http://localhost:8000/api
```

---

## 🧪 Testing

### Test the Backend
```bash
   # Health check
   curl http://localhost:8000/health

   # Test authentication
   curl -X POST http://localhost:8000/api/auth/login \
   -H "Content-Type: application/x-www-form-urlencoded" \
   -d "username=demo@gym.com&password=demo123"
```

### Test the Frontend
1. Open http://localhost:5173
2. Login with test credentials
3. Try creating a workout
4. Log a meal
5. Send a chat message

## 📦 Building for Production

### Backend
```bash
   # Use gunicorn for production
   pip install gunicorn
   gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Frontend
```bash
   cd frontend
   npm run build
   # Build output will be in dist/ folder
```

---

## 🔒 Security Features

- JWT-based authentication
- Password hashing with bcrypt
- CORS protection
- Input validation with Pydantic
- SQL injection prevention (SQLAlchemy ORM)
- Environment variable configuration

---

## 🎨 UI Features

- **Responsive Design** - Works on desktop, tablet, and mobile
- **Dark Mode Ready** - Clean color palette
- **Beautiful Gradients** - Modern UI with gradient backgrounds
- **Interactive Charts** - Real-time data visualization
- **Smooth Animations** - Enhanced user experience
- **Loading States** - Clear feedback for async operations

---

## 📱 Pages Overview

1. **Login/Register** - User authentication
2. **Dashboard** - Overview of fitness stats and quick actions
3. **Live Workout** - Real-time workout tracking with AI feedback
4. **Workout History** - View and manage past workouts
5. **Diet Planner** - Generate plans and log meals
6. **Chat Buddy** - AI-powered fitness assistant
7. **Analytics** - Detailed charts and insights
8. **Profile** - User settings, BMI/TDEE calculators

---

## 🐛 Known Issues & Limitations

- Camera integration for pose detection is not fully implemented
- OpenAI API key required for AI features (optional)
- Large file uploads not supported
- Real-time notifications not implemented

---

## 🔮 Future Enhancements

- [ ] Mobile app (React Native)
- [ ] Social features (friend workouts, challenges)
- [ ] Wearable device integration
- [ ] Advanced meal planning with recipes
- [ ] Video exercise library
- [ ] Personal trainer matching
- [ ] Gamification (achievements, badges)
- [ ] Offline mode support

---

## 🤝 Contributing

This is a portfolio/academic project. For significant changes:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Soumyadeep Saha**
- Email: Soumyadeeps006@gmail.com
- GitHub: [@Soumyadeeps006](https://github.com/Soumyadeeps006)
- LinkedIn: [Soumyadeep Saha](https://linkedin.com/in/soumyadeep-saha-6a9751272)

---

## 🙏 Acknowledgments

- FastAPI for the excellent web framework
- React team for the amazing UI library
- Tailwind CSS for the utility-first CSS framework
- OpenAI for AI capabilities
- MediaPipe for pose detection
- Recharts for data visualization

---

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Email: Soumyadeeps006@gmail.com

---

## 🎓 Academic Context

This project was developed as part of [Artificial Intelligence October 2025] at [Unlox Academy].

**Course:** [Artificial Intelligence]
**Semester:** [October 2025]
**Instructor:** [Krishna Pal Deora]

---

**Built with ❤️ using FastAPI, React, and AI**

Last Updated: January 4, 2026
Version: 1.0.0