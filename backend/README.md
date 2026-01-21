# 🏋️ AI Gym Assistant - Backend

FastAPI-based backend API for the AI Gym Assistant fitness tracking application.

![Python](https://img.shields.io/badge/python-3.11+-green.svg)
![FastAPI](https://img.shields.io/badge/fastapi-0.100+-009688.svg)
![PostgreSQL](https://img.shields.io/badge/postgresql-12+-316192.svg)

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11 or higher
- PostgreSQL 12+
- pip (Python package manager)
- Virtual environment tool (venv)

### Installation

```bash
   # Create virtual environment
   python -m venv venv

   # Activate virtual environment
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate

   # Install dependencies
   pip install -r requirements.txt

   # Create environment file
   cp .env.example .env
   # Edit .env with your configuration

   # Initialize database
   python scripts/setup_complete.py

   # Seed test data (optional)
   python scripts/seed_data.py

   # Start development server
   uvicorn app.main:app --reload
```

The API will be available at **http://localhost:8000**

API Documentation: **http://localhost:8000/docs**

---

## 🛠️ Tech Stack

- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - SQL toolkit and ORM
- **PostgreSQL** - Relational database
- **Pydantic** - Data validation
- **JWT** - JSON Web Tokens for authentication
- **Bcrypt** - Password hashing
- **OpenAI API** - AI-powered features
- **MediaPipe** - Pose detection (planned)
- **Uvicorn** - ASGI server

---

## 📁 Project Structure

```
   backend/
   ├── app/
   │   ├── main.py                 # FastAPI application entry point
   │   │
   │   ├── api/                    # API endpoints (35+ routes)
   │   │   ├── __init__.py
   │   │   ├── auth.py             # Authentication (login, register, logout)
   │   │   ├── users.py            # User management
   │   │   ├── workouts.py         # Workout tracking & management
   │   │   ├── diet.py             # Diet planning & meal logging
   │   │   ├── chat.py             # AI chatbot integration
   │   │   ├── analytics.py        # Statistics & predictions
   │   │   └── iot.py              # IoT device endpoints
   │   │
   │   ├── models/                 # SQLAlchemy models (7 tables)
   │   │   ├── __init__.py
   │   │   ├── user.py             # User model
   │   │   ├── workout.py          # Workout session model
   │   │   ├── exercise.py         # Exercise model
   │   │   ├── diet.py             # Diet plan & meal log models
   │   │   ├── chat.py             # Chat message model
   │   │   └── analytics.py        # Analytics model
   │   │
   │   ├── schemas/                # Pydantic schemas (request/response)
   │   │   ├── __init__.py
   │   │   ├── user.py
   │   │   ├── workout.py
   │   │   ├── diet.py
   │   │   ├── chat.py
   │   │   └── analytics.py
   │   │
   │   ├── ai/                     # AI integration modules
   │   │   ├── __init__.py
   │   │   ├── chatbot.py          # OpenAI chatbot
   │   │   ├── diet_planner.py     # AI diet generation
   │   │   ├── form_analyzer.py    # Exercise form analysis
   │   │   └── predictor.py        # Habit prediction
   │   │
   │   ├── utils/                  # Utility functions
   │   │   ├── __init__.py
   │   │   ├── security.py         # JWT, password hashing
   │   │   ├── calculations.py     # BMI, TDEE, macros
   │   │   └── helpers.py          # Common helpers
   │   │
   │   └── database/               # Database configuration
   │       ├── __init__.py
   │       └── connection.py       # DB connection & session
   │
   ├── scripts/                    # Setup and utility scripts
   │   ├── setup_complete.py       # Database initialization
   │   ├── seed_data.py            # Test data seeding
   │   └── migrate.py              # Database migrations
   │
   ├── tests/                      # Unit tests (planned)
   │   ├── __init__.py
   │   ├── test_auth.py
   │   ├── test_workouts.py
   │   └── test_diet.py
   │
   ├── requirements.txt            # Python dependencies
   ├── .env                        # Environment variables (not in git)
   ├── .env.example                # Example environment file
   └── README.md                   # This file
```

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```env
   # Database
   DATABASE_URL=postgresql://postgres:password@localhost:5432/ai_gym_db

   # Security
   SECRET_KEY=your-secret-key-change-in-production-min-32-chars
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=10080

   # AI Features (Optional)
   OPENAI_API_KEY=sk-your-openai-api-key-here

   # CORS (for frontend)
   ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000

   # Development
   DEBUG=True
```

### Database Setup

```bash
   # Create PostgreSQL database
   psql -U postgres
   CREATE DATABASE ai_gym_db;
   \q

   # Run setup script
   python scripts/setup_complete.py
```

---

## 🗄️ Database Schema

### Tables Overview

1. **users** - User accounts and profiles
   - id, email, password_hash, name, age, height, weight, gender, fitness_goal
   - created_at, updated_at

2. **workout_sessions** - Workout tracking
   - id, user_id, start_time, end_time, total_duration, calories_burned
   - workout_type, notes

3. **exercises** - Exercise details per workout
   - id, workout_id, exercise_name, sets, reps, weight, duration
   - calories_burned, notes

4. **diet_plans** - AI-generated diet plans
   - id, user_id, plan_data (JSON), daily_calories, macros
   - created_at, is_active

5. **meal_logs** - Daily meal tracking
   - id, user_id, meal_type, food_items, calories, protein, carbs, fats
   - logged_at

6. **chat_messages** - AI chat history
   - id, user_id, message, response, timestamp

7. **user_analytics** - Performance analytics
   - id, user_id, date, workout_count, total_calories_burned
   - avg_workout_duration, habit_score

### Relationships

```
   users (1) ──── (many) workout_sessions
   users (1) ──── (many) diet_plans
   users (1) ──── (many) meal_logs
   users (1) ──── (many) chat_messages
   users (1) ──── (many) user_analytics
   workout_sessions (1) ──── (many) exercises
```

---

## 📚 API Endpoints

### Authentication (`/api/auth`)

```
   POST   /register              Register new user
   POST   /login                 Login user (returns JWT)
   GET    /me                    Get current user profile
   POST   /logout                Logout user
   PUT    /update-profile        Update user profile
```

### Users (`/api/users`)

```
   GET    /                      Get all users (admin)
   GET    /{user_id}             Get user by ID
   PUT    /{user_id}             Update user
   DELETE /{user_id}             Delete user (admin)
```

### Workouts (`/api/workouts`)

```
   POST   /start                 Start new workout session
   POST   /{workout_id}/end      End workout session
   POST   /{workout_id}/exercises Add exercise to workout
   GET    /history               Get workout history (paginated)
   GET    /{workout_id}          Get workout details
   PUT    /{workout_id}          Update workout
   DELETE /{workout_id}          Delete workout
   GET    /statistics            Get workout statistics
```

### Diet (`/api/diet`)

```
   POST   /generate-plan         Generate AI diet plan
   GET    /current-plan          Get active diet plan
   POST   /log-meal              Log a meal
   GET    /meal-logs             Get meal logs (filtered by date)
   GET    /daily-summary         Get daily nutrition summary
   DELETE /meal-logs/{log_id}    Delete meal log
```

### Chat (`/api/chat`)

```
   POST   /send-message          Send message to AI chatbot
   GET    /history               Get chat history
   DELETE /history               Clear chat history
```

### Analytics (`/api/analytics`)

```
   GET    /weekly                Get weekly statistics
   GET    /monthly               Get monthly statistics
   GET    /prediction            Get habit predictions
   GET    /user-stats            Get comprehensive user stats
   GET    /trends                Get performance trends
```

### Health & System

```
   GET    /health                Health check endpoint
   GET    /docs                  Swagger API documentation
   GET    /redoc                 ReDoc API documentation
```

---

## 🔐 Authentication & Security

### JWT Authentication

The API uses JWT tokens for authentication:

```python
   # Login returns access token
   {
   "access_token": "eyJhbGc...",
   "token_type": "bearer"
   }

   # Include in requests
   Authorization: Bearer <access_token>
```

### Password Security

- Passwords hashed using bcrypt
- Minimum 6 characters required
- Stored as hashes, never plain text

### CORS

Configured to allow requests from frontend origins:

```python
   app.add_middleware(
      CORSMiddleware,
      allow_origins=["http://localhost:5173"],
      allow_credentials=True,
      allow_methods=["*"],
      allow_headers=["*"],
   )
```

---

## 🤖 AI Features

### 1. AI Chatbot (`app/ai/chatbot.py`)

Powered by OpenAI GPT API:
- Answers fitness questions
- Provides workout advice
- Offers nutritional guidance
- Maintains conversation context

```python
   from app.ai.chatbot import get_ai_response

   response = await get_ai_response(
      message="How many calories should I eat?",
      user_context=user_data
   )
```

### 2. Diet Planner (`app/ai/diet_planner.py`)

Generates personalized meal plans:
- Based on TDEE calculation
- Considers fitness goals
- Adjusts macros automatically
- Creates daily meal schedule

### 3. Form Analyzer (`app/ai/form_analyzer.py`)

Exercise form analysis (MediaPipe integration):
- Real-time pose detection
- Form correction feedback
- Injury prevention tips

### 4. Habit Predictor (`app/ai/predictor.py`)

Machine learning predictions:
- Workout consistency scoring
- Goal achievement probability
- Personalized recommendations

---

## 🧮 Calculations & Utilities

### BMI Calculation

```python
   from app.utils.calculations import calculate_bmi

   bmi = calculate_bmi(weight_kg=70, height_cm=175)
   # Returns: 22.86
```

### TDEE Calculation

```python
   from app.utils.calculations import calculate_tdee

   tdee = calculate_tdee(
      weight=70,
      height=175,
      age=25,
      gender="male",
      activity_level="moderate"
   )
   # Returns daily calorie needs
```

### Macro Distribution

```python
   from app.utils.calculations import calculate_macros

   macros = calculate_macros(
      daily_calories=2500,
      goal="muscle_gain"
   )
   # Returns: {protein: g, carbs: g, fats: g}
```

---

## 🧪 Testing

### Run Tests

```bash
   # Install test dependencies
   pip install pytest pytest-asyncio httpx

   # Run all tests
   pytest

   # Run with coverage
   pytest --cov=app tests/

   # Run specific test file
   pytest tests/test_auth.py
```

### Manual API Testing

Using curl:

```bash
   # Health check
   curl http://localhost:8000/health

   # Register user
   curl -X POST http://localhost:8000/api/auth/register \
   -H "Content-Type: application/json" \
   -d '{
      "email": "test@example.com",
      "password": "test123",
      "name": "Test User"
   }'

   # Login
   curl -X POST http://localhost:8000/api/auth/login \
   -H "Content-Type: application/x-www-form-urlencoded" \
   -d "username=test@example.com&password=test123"
```

---

## 📊 Database Migrations

### Using Alembic (Future)

```bash
   # Initialize Alembic
   alembic init alembic

   # Create migration
   alembic revision --autogenerate -m "Description"

   # Apply migrations
   alembic upgrade head

   # Rollback
   alembic downgrade -1
```

---

## 🚀 Deployment

### Production Setup

```bash
   # Install production server
   pip install gunicorn

   # Run with Gunicorn
   gunicorn app.main:app \
   -w 4 \
   -k uvicorn.workers.UvicornWorker \
   --bind 0.0.0.0:8000
```

### Environment Configuration

Update `.env` for production:

```env
   DEBUG=False
   DATABASE_URL=postgresql://user:pass@prod-db:5432/ai_gym_db
   SECRET_KEY=<generate-secure-key>
   ALLOWED_ORIGINS=https://yourdomain.com
```

### Docker Deployment

```dockerfile
   FROM python:3.11-slim

   WORKDIR /app

   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt

   COPY . .

   CMD ["gunicorn", "app.main:app", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", "--bind", "0.0.0.0:8000"]
```

---

## 🐛 Common Issues

### Database Connection Error

```bash
   # Check PostgreSQL is running
   # Windows: Services → PostgreSQL
   # Linux: sudo systemctl status postgresql

   # Verify DATABASE_URL in .env
   # Test connection
   psql -U postgres -d ai_gym_db
```

### Port Already in Use

```bash
   # Find process using port 8000
   # Windows:
   netstat -ano | findstr :8000

   # Linux/Mac:
   lsof -i :8000

   # Kill process or use different port
   uvicorn app.main:app --reload --port 8001
```

### Import Errors

```bash
   # Ensure virtual environment is activated
   # Reinstall dependencies
   pip install -r requirements.txt --upgrade
```

---

## 📈 Performance Optimization

### Database Optimization

- Use indexes on frequently queried columns
- Implement connection pooling
- Add caching for static data
- Use `select_related()` for joins

### API Optimization

- Enable response compression
- Implement rate limiting
- Use async/await for I/O operations
- Cache expensive calculations

---

## 🔒 Security Best Practices

- ✅ Use environment variables for secrets
- ✅ Enable HTTPS in production
- ✅ Implement rate limiting
- ✅ Validate all input data
- ✅ Use parameterized queries (SQLAlchemy)
- ✅ Keep dependencies updated
- ✅ Implement proper error handling
- ✅ Log security events

---

## 📝 Development Guidelines

### Code Style

- Follow PEP 8 style guide
- Use type hints
- Write docstrings for functions
- Keep functions small and focused

### Git Workflow

```bash
   # Create feature branch
   git checkout -b feature/new-endpoint

   # Make changes and commit
   git add .
   git commit -m "Add new endpoint for X"

   # Push and create PR
   git push origin feature/new-endpoint
```

---

## 🔮 Future Enhancements

- [ ] Implement GraphQL API
- [ ] Add Redis caching
- [ ] Implement WebSocket for real-time updates
- [ ] Add Celery for background tasks
- [ ] Implement API rate limiting
- [ ] Add comprehensive test suite
- [ ] Set up CI/CD pipeline
- [ ] Add API versioning
- [ ] Implement advanced analytics with ML models
- [ ] Add multi-language support

---

## 📚 Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org)
- [Pydantic Documentation](https://docs.pydantic.dev)
- [PostgreSQL Documentation](https://www.postgresql.org/docs)
- [OpenAI API Documentation](https://platform.openai.com/docs)

---

## 🤝 Contributing

When adding new features:

1. Create new endpoint in appropriate `api/` file
2. Define Pydantic schemas in `schemas/`
3. Add database models if needed
4. Update this README with new endpoints
5. Write tests for new functionality
6. Update API documentation

---

## 📞 Support

For backend-specific issues:
- Check logs: `tail -f app.log`
- Verify database connection
- Test endpoints in `/docs`
- Check environment variables

---

**Part of the AI Gym Assistant project**

Frontend Repository: [ai-gym-assistant/frontend](https://github.com/Soumyadeeps006/ai-gym-assistant/tree/main/frontend)

Built with ⚡ FastAPI + 🐘 PostgreSQL + 🤖 AI