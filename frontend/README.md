# 🏋️ AI Gym Assistant - Frontend

React-based frontend for the AI Gym Assistant fitness tracking application.

![React](https://img.shields.io/badge/react-18.0+-blue.svg)
![Vite](https://img.shields.io/badge/vite-5.0+-purple.svg)
![TailwindCSS](https://img.shields.io/badge/tailwindcss-3.0+-06B6D4.svg)

---

## 🚀 Quick Start

### Prerequisites
- Node.js 16+ and npm
- Backend server running on `http://localhost:8000`

### Installation

```bash
   # Install dependencies
   npm install

   # Create environment file
   cp .env.example .env

   # Start development server
   npm run dev
```

The app will be available at **http://localhost:5173**

---

## 🛠️ Tech Stack

- **React 18** - UI library
- **Vite** - Build tool and dev server
- **React Router v6** - Client-side routing
- **Tailwind CSS** - Utility-first CSS framework
- **Axios** - HTTP client
- **Recharts** - Data visualization
- **Heroicons** - Icon library

---

## 📁 Project Structure

```
   frontend/
   ├── src/
   │   ├── pages/              # Main application pages
   │   │   ├── Login.jsx       # User login
   │   │   ├── Register.jsx    # User registration
   │   │   ├── Dashboard.jsx   # Main dashboard
   │   │   ├── LiveWorkout.jsx # Real-time workout tracking
   │   │   ├── WorkoutHistory.jsx
   │   │   ├── DietPlanner.jsx # Diet planning & meal logging
   │   │   ├── ChatBuddy.jsx   # AI chatbot
   │   │   ├── Analytics.jsx   # Charts and insights
   │   │   └── Profile.jsx     # User profile & calculators
   │   │
   │   ├── components/         # Reusable components
   │   │   ├── Navbar.jsx
   │   │   ├── StatCard.jsx
   │   │   └── ...
   │   │
   │   ├── services/           # API service modules
   │   │   ├── api.js          # Axios configuration
   │   │   ├── authService.js
   │   │   ├── workoutService.js
   │   │   ├── dietService.js
   │   │   ├── chatService.js
   │   │   └── analyticsService.js
   │   │
   │   ├── contexts/           # React contexts
   │   │   └── AuthContext.jsx # Authentication state
   │   │
   │   ├── App.jsx             # Main app component
   │   ├── main.jsx            # Entry point
   │   └── index.css           # Global styles
   │
   ├── public/                 # Static assets
   ├── .env                    # Environment variables
   ├── package.json            # Dependencies
   ├── vite.config.js          # Vite configuration
   └── tailwind.config.js      # Tailwind configuration
```

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the frontend directory:

```env
   VITE_API_URL=http://localhost:8000/api
```

### Available Scripts

```bash
   # Start development server with HMR
   npm run dev

   # Build for production
   npm run build

   # Preview production build
   npm run preview

   # Run ESLint
   npm run lint
```

---

## 🎨 Features

### Pages

1. **Login/Register** - User authentication with form validation
2. **Dashboard** - Overview with quick stats and action cards
3. **Live Workout** - Track exercises in real-time
4. **Workout History** - View and manage past workouts
5. **Diet Planner** - Generate AI meal plans and log food
6. **Chat Buddy** - AI-powered fitness assistant
7. **Analytics** - Interactive charts and performance insights
8. **Profile** - User settings, BMI/TDEE calculators, body stats

### UI Components

- Responsive navigation with user menu
- Stat cards with gradient backgrounds
- Loading states and error handling
- Modal dialogs for forms
- Interactive charts (line, bar, pie)
- Toast notifications (planned)

---

## 🔌 API Integration

The frontend communicates with the FastAPI backend through service modules:

```javascript
   // Example: workoutService.js
   import api from './api';

   export const startWorkout = (workoutData) => {
   return api.post('/workouts/start', workoutData);
   };

   export const getWorkoutHistory = (params) => {
   return api.get('/workouts/history', { params });
   };
```

All API calls use Axios interceptors for:
- Adding JWT tokens to requests
- Handling 401 errors (auto-logout)
- Request/response logging

---

## 🎨 Styling

### Tailwind CSS

The app uses Tailwind CSS with custom configuration:

```javascript
   // tailwind.config.js
   theme: {
   extend: {
      colors: {
         primary: {...},
         secondary: {...}
      }
   }
   }
```

### Color Palette

- **Primary:** Blue gradients for main actions
- **Secondary:** Purple/pink for accents
- **Success:** Green for positive actions
- **Warning:** Yellow for cautions
- **Error:** Red for errors

---

## 🔐 Authentication Flow

1. User logs in via `/login`
2. JWT token stored in localStorage
3. Token added to all API requests via Axios interceptor
4. AuthContext provides user state across app
5. Protected routes redirect to login if unauthenticated

---

## 📱 Responsive Design

The app is fully responsive with breakpoints:

- **Mobile:** < 640px
- **Tablet:** 640px - 1024px
- **Desktop:** > 1024px

All components adapt to screen size using Tailwind's responsive utilities.

---

## 🚧 Development Guidelines

### Code Style

- Use functional components with hooks
- Keep components small and focused
- Use meaningful variable names
- Add comments for complex logic

### State Management

- Use `useState` for local state
- Use `useContext` for global state (auth)
- Use `useEffect` for side effects
- Consider React Query for server state (future)

### File Naming

- Components: PascalCase (e.g., `WorkoutCard.jsx`)
- Services: camelCase (e.g., `authService.js`)
- Pages: PascalCase (e.g., `Dashboard.jsx`)

---

## 🐛 Common Issues

### Port Already in Use

```bash
   # Kill process on port 5173
   npx kill-port 5173

   # Or specify different port
   npm run dev -- --port 3000
```

### API Connection Errors

- Check backend is running on port 8000
- Verify `VITE_API_URL` in `.env`
- Check browser console for CORS errors

### Build Errors

```bash
   # Clear cache and reinstall
   rm -rf node_modules package-lock.json
   npm install
```

---

## 📦 Building for Production

```bash
   # Create optimized build
   npm run build

   # Output will be in dist/ folder
```

### Deployment

The built files can be deployed to:
- Netlify
- Vercel
- AWS S3 + CloudFront
- GitHub Pages
- Any static hosting service

**Note:** Update `VITE_API_URL` to point to production backend.

---

## 🔮 Future Enhancements

- [ ] Add TypeScript support
- [ ] Implement React Query for data fetching
- [ ] Add toast notification library
- [ ] Add form validation with Formik/React Hook Form
- [ ] Implement dark mode toggle
- [ ] Add PWA support
- [ ] Add unit tests (Vitest)
- [ ] Add E2E tests (Playwright)

---

## 📚 Resources

- [React Documentation](https://react.dev)
- [Vite Documentation](https://vitejs.dev)
- [Tailwind CSS](https://tailwindcss.com)
- [React Router](https://reactrouter.com)
- [Recharts](https://recharts.org)

---

## 🤝 Contributing

When adding new features:

1. Create components in `src/components/`
2. Add API calls to appropriate service file
3. Follow existing code style and patterns
4. Test on mobile and desktop
5. Update this README if needed

---

## 📞 Support

For frontend-specific issues:
- Check browser console for errors
- Verify API endpoints are correct
- Ensure backend is running
- Review component props and state

---

**Part of the AI Gym Assistant project**

Backend Repository: [ai-gym-assistant](https://github.com/Soumyadeeps006/ai-gym-assistant)

Built with ⚛️ React + ⚡ Vite