import { useState } from 'react';
import { Dumbbell, User, LogOut, Menu, X } from 'lucide-react';

const Navbar = ({ user = { username: 'Demo User' }, onLogout = () => {} }) => {
  const [showUserMenu, setShowUserMenu] = useState(false);
  const [showMobileMenu, setShowMobileMenu] = useState(false);

  return (
    <nav className="bg-gradient-to-r from-blue-600 to-purple-600 text-white shadow-lg">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          {/* Logo */}
          <div className="flex items-center space-x-2 cursor-pointer hover:opacity-80 transition">
            <Dumbbell className="w-8 h-8" />
            <span className="text-xl font-bold">AI Gym Assistant</span>
          </div>

          {/* Desktop Navigation */}
          <div className="hidden md:flex items-center space-x-6">
            <a href="#dashboard" className="hover:text-blue-200 transition">
              Dashboard
            </a>
            <a href="#live-workout" className="hover:text-blue-200 transition">
              Live Workout
            </a>
            <a href="#workout-history" className="hover:text-blue-200 transition">
              History
            </a>
            <a href="#diet-planner" className="hover:text-blue-200 transition">
              Diet Plan
            </a>
            <a href="#chat" className="hover:text-blue-200 transition">
              Chat Buddy
            </a>
            <a href="#analytics" className="hover:text-blue-200 transition">
              Analytics
            </a>
          </div>

          {/* User Menu */}
          <div className="hidden md:flex items-center space-x-4">
            <div className="relative">
              <button
                onClick={() => setShowUserMenu(!showUserMenu)}
                className="flex items-center space-x-2 bg-white/10 hover:bg-white/20 px-4 py-2 rounded-lg transition"
              >
                <User className="w-5 h-5" />
                <span className="text-sm">{user.username}</span>
              </button>

              {showUserMenu && (
                <>
                  <div
                    className="fixed inset-0 z-10"
                    onClick={() => setShowUserMenu(false)}
                  />
                  <div className="absolute right-0 mt-2 w-48 bg-white text-gray-800 rounded-lg shadow-xl py-2 z-20">
                    <a
                      href="#profile"
                      className="block px-4 py-2 hover:bg-gray-100 transition"
                      onClick={() => setShowUserMenu(false)}
                    >
                      <div className="flex items-center space-x-2">
                        <User className="w-4 h-4" />
                        <span>Profile</span>
                      </div>
                    </a>
                    <button
                      onClick={() => {
                        setShowUserMenu(false);
                        onLogout();
                      }}
                      className="w-full text-left px-4 py-2 hover:bg-gray-100 transition text-red-600"
                    >
                      <div className="flex items-center space-x-2">
                        <LogOut className="w-4 h-4" />
                        <span>Logout</span>
                      </div>
                    </button>
                  </div>
                </>
              )}
            </div>
          </div>

          {/* Mobile Menu Button */}
          <button
            onClick={() => setShowMobileMenu(!showMobileMenu)}
            className="md:hidden p-2 rounded-lg hover:bg-white/10 transition"
          >
            {showMobileMenu ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
          </button>
        </div>

        {/* Mobile Menu */}
        {showMobileMenu && (
          <div className="md:hidden py-4 space-y-2 border-t border-white/20">
            <a
              href="#dashboard"
              className="block py-2 hover:bg-white/10 px-4 rounded transition"
              onClick={() => setShowMobileMenu(false)}
            >
              Dashboard
            </a>
            <a
              href="#live-workout"
              className="block py-2 hover:bg-white/10 px-4 rounded transition"
              onClick={() => setShowMobileMenu(false)}
            >
              Live Workout
            </a>
            <a
              href="#workout-history"
              className="block py-2 hover:bg-white/10 px-4 rounded transition"
              onClick={() => setShowMobileMenu(false)}
            >
              History
            </a>
            <a
              href="#diet-planner"
              className="block py-2 hover:bg-white/10 px-4 rounded transition"
              onClick={() => setShowMobileMenu(false)}
            >
              Diet Plan
            </a>
            <a
              href="#chat"
              className="block py-2 hover:bg-white/10 px-4 rounded transition"
              onClick={() => setShowMobileMenu(false)}
            >
              Chat Buddy
            </a>
            <a
              href="#analytics"
              className="block py-2 hover:bg-white/10 px-4 rounded transition"
              onClick={() => setShowMobileMenu(false)}
            >
              Analytics
            </a>
            <a
              href="#profile"
              className="block py-2 hover:bg-white/10 px-4 rounded transition"
              onClick={() => setShowMobileMenu(false)}
            >
              Profile
            </a>
            <button
              onClick={() => {
                onLogout();
                setShowMobileMenu(false);
              }}
              className="w-full text-left py-2 hover:bg-white/10 px-4 rounded transition text-red-200"
            >
              Logout
            </button>
          </div>
        )}
      </div>
    </nav>
  );
};

// Demo App
export default function App() {
  const [user] = useState({ username: 'John Doe' });

  const handleLogout = () => {
    alert('Logout clicked!');
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar user={user} onLogout={handleLogout} />
      
      <div className="max-w-7xl mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold text-gray-800 mb-4">
          Navbar Component Demo
        </h1>
        <p className="text-gray-600 mb-4">
          ✅ Responsive design with mobile menu<br/>
          ✅ User dropdown menu<br/>
          ✅ All navigation links<br/>
          ✅ Gradient background<br/>
          ✅ Smooth transitions
        </p>
        
        <div className="bg-white rounded-lg shadow-md p-6 mt-8">
          <h2 className="text-xl font-bold mb-4">How to Use in Your Project:</h2>
          <pre className="bg-gray-100 p-4 rounded text-sm overflow-x-auto">
{`// Save as: frontend/src/components/layout/Navbar.jsx
import Navbar from './components/layout/Navbar';
import { useAuth } from './hooks/useAuth';

function App() {
  const { user, logout } = useAuth();
  
  return (
    <>
      <Navbar user={user} onLogout={logout} />
      {/* Your pages here */}
    </>
  );
}`}
          </pre>
        </div>
      </div>
    </div>
  );
}