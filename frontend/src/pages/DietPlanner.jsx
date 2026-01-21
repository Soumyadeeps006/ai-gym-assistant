import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { getCurrentPlan, generateDietPlan, logMeal, getMealLogs, getDailySummary } from '../services/dietService';

export default function DietPlanner() {
  const [mealName, setMealName] = useState('');
  const [calories, setCalories] = useState('');
  const [protein, setProtein] = useState('');
  const [carbs, setCarbs] = useState('');
  const [fats, setFats] = useState('');
  
  const [currentPlan, setCurrentPlan] = useState(null);
  const [meals, setMeals] = useState([]);
  const [dailySummary, setDailySummary] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      setLoading(true);
      
      // Load current plan
      try {
        const plan = await getCurrentPlan();
        setCurrentPlan(plan);
      } catch (err) {
        console.log('No current plan:', err);
      }
      
      // Load meals
      const mealsData = await getMealLogs();
      setMeals(mealsData);
      
      // Load daily summary
      const summary = await getDailySummary();
      setDailySummary(summary);
      
    } catch (err) {
      console.error('Failed to load diet data:', err);
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleGeneratePlan = async () => {
    try {
      setLoading(true);
      const plan = await generateDietPlan({
        target_calories: 2200,
        dietary_preferences: 'balanced'
      });
      setCurrentPlan(plan);
      alert('Diet plan generated successfully!');
    } catch (err) {
      console.error('Failed to generate plan:', err);
      alert('Failed to generate plan: ' + err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleLogMeal = async (e) => {
    e.preventDefault();
    
    try {
      await logMeal({
        meal_name: mealName,
        calories: parseInt(calories),
        protein: parseFloat(protein) || 0,
        carbs: parseFloat(carbs) || 0,
        fats: parseFloat(fats) || 0
      });
      
      // Reset form
      setMealName('');
      setCalories('');
      setProtein('');
      setCarbs('');
      setFats('');
      
      // Reload data
      await loadData();
      alert('Meal logged successfully!');
    } catch (err) {
      console.error('Failed to log meal:', err);
      alert('Failed to log meal: ' + err.message);
    }
  };

  const formatTime = (dateString) => {
    return new Date(dateString).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  const progressPercentage = dailySummary 
    ? (dailySummary.total_calories / (currentPlan?.target_calories || 2200)) * 100
    : 0;

  if (loading && !dailySummary) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading diet planner...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Navigation */}
      <nav className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center space-x-3">
              <Link to="/dashboard" className="text-gray-600 hover:text-gray-800">
                <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
                </svg>
              </Link>
              <h1 className="text-xl font-bold text-gray-800">Diet Planner</h1>
            </div>
            <Link to="/dashboard" className="px-4 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition">
              Dashboard
            </Link>
          </div>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Main Content */}
          <div className="lg:col-span-2 space-y-6">
            {/* Daily Progress */}
            <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
              <h2 className="text-lg font-bold text-gray-800 mb-4">Today's Progress</h2>
              
              {/* Calorie Progress */}
              <div className="mb-6">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-sm font-medium text-gray-600">Calories</span>
                  <span className="text-sm font-bold text-gray-800">
                    {dailySummary?.total_calories || 0} / {currentPlan?.target_calories || 2200} cal
                  </span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-3">
                  <div
                    className="bg-gradient-to-r from-green-500 to-emerald-600 h-3 rounded-full transition-all"
                    style={{ width: `${Math.min(progressPercentage, 100)}%` }}
                  />
                </div>
                <p className="text-xs text-gray-600 mt-1">
                  {dailySummary && (currentPlan?.target_calories - dailySummary.total_calories) > 0 
                    ? `${currentPlan.target_calories - dailySummary.total_calories} calories remaining`
                    : 'Target reached! 🎉'
                  }
                </p>
              </div>

              {/* Macros */}
              <div className="grid grid-cols-3 gap-4">
                <div className="bg-blue-50 rounded-lg p-4">
                  <p className="text-xs text-gray-600 mb-1">Protein</p>
                  <p className="text-xl font-bold text-blue-600">
                    {dailySummary?.total_protein || 0}g
                  </p>
                  <p className="text-xs text-gray-600">of {currentPlan?.target_protein || 150}g</p>
                </div>
                <div className="bg-orange-50 rounded-lg p-4">
                  <p className="text-xs text-gray-600 mb-1">Carbs</p>
                  <p className="text-xl font-bold text-orange-600">
                    {dailySummary?.total_carbs || 0}g
                  </p>
                  <p className="text-xs text-gray-600">of {currentPlan?.target_carbs || 220}g</p>
                </div>
                <div className="bg-purple-50 rounded-lg p-4">
                  <p className="text-xs text-gray-600 mb-1">Fats</p>
                  <p className="text-xl font-bold text-purple-600">
                    {dailySummary?.total_fats || 0}g
                  </p>
                  <p className="text-xs text-gray-600">of {currentPlan?.target_fats || 70}g</p>
                </div>
              </div>
            </div>

            {/* Today's Meals */}
            <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
              <h2 className="text-lg font-bold text-gray-800 mb-4">Today's Meals</h2>
              
              {meals.length === 0 ? (
                <div className="text-center py-8">
                  <p className="text-gray-600">No meals logged today. Start tracking your nutrition!</p>
                </div>
              ) : (
                <div className="space-y-3">
                  {meals.map((meal) => (
                    <div
                      key={meal.id}
                      className="flex items-center justify-between p-4 bg-gray-50 rounded-lg hover:bg-gray-100 transition"
                    >
                      <div>
                        <h3 className="font-semibold text-gray-800">{meal.meal_name}</h3>
                        <p className="text-sm text-gray-600">{formatTime(meal.logged_at)}</p>
                      </div>
                      <div className="text-right">
                        <p className="font-bold text-gray-800">{meal.calories} cal</p>
                        <p className="text-xs text-gray-600">
                          P: {meal.protein}g • C: {meal.carbs}g • F: {meal.fats}g
                        </p>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>

          {/* Sidebar */}
          <div className="space-y-6">
            {/* Log Meal Form */}
            <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
              <h3 className="text-lg font-bold text-gray-800 mb-4">Log a Meal</h3>
              
              <form onSubmit={handleLogMeal} className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Meal Name
                  </label>
                  <input
                    type="text"
                    value={mealName}
                    onChange={(e) => setMealName(e.target.value)}
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none"
                    placeholder="e.g., Chicken & Rice"
                    required
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Calories
                  </label>
                  <input
                    type="number"
                    value={calories}
                    onChange={(e) => setCalories(e.target.value)}
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none"
                    placeholder="450"
                    required
                  />
                </div>

                <div className="grid grid-cols-3 gap-2">
                  <div>
                    <label className="block text-xs font-medium text-gray-700 mb-1">
                      Protein (g)
                    </label>
                    <input
                      type="number"
                      value={protein}
                      onChange={(e) => setProtein(e.target.value)}
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none text-sm"
                      placeholder="30"
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-medium text-gray-700 mb-1">
                      Carbs (g)
                    </label>
                    <input
                      type="number"
                      value={carbs}
                      onChange={(e) => setCarbs(e.target.value)}
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none text-sm"
                      placeholder="50"
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-medium text-gray-700 mb-1">
                      Fats (g)
                    </label>
                    <input
                      type="number"
                      value={fats}
                      onChange={(e) => setFats(e.target.value)}
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none text-sm"
                      placeholder="15"
                    />
                  </div>
                </div>

                <button
                  type="submit"
                  className="w-full bg-gradient-to-r from-green-500 to-emerald-600 text-white py-3 rounded-lg font-semibold hover:from-green-600 hover:to-emerald-700 transition"
                >
                  Log Meal
                </button>
              </form>
            </div>

            {/* AI Diet Suggestions */}
            <div className="bg-gradient-to-br from-indigo-500 to-purple-600 rounded-xl shadow-sm p-6 text-white">
              <h3 className="text-lg font-bold mb-3">🍎 AI Suggestions</h3>
              {currentPlan ? (
                <div className="space-y-2 text-sm mb-4">
                  <p>• {currentPlan.meal_suggestions || 'Stay consistent with your meal plan'}</p>
                  <p>• Stay hydrated - drink 2L water today</p>
                  <p>• Great job tracking your nutrition!</p>
                </div>
              ) : (
                <ul className="space-y-2 text-sm mb-4">
                  <li className="flex items-start space-x-2">
                    <span>•</span>
                    <span>Generate a personalized meal plan</span>
                  </li>
                  <li className="flex items-start space-x-2">
                    <span>•</span>
                    <span>Track your daily nutrition</span>
                  </li>
                  <li className="flex items-start space-x-2">
                    <span>•</span>
                    <span>Get AI-powered recommendations</span>
                  </li>
                </ul>
              )}
              <button 
                onClick={handleGeneratePlan}
                disabled={loading}
                className="w-full bg-white/20 hover:bg-white/30 text-white py-2 rounded-lg font-medium transition disabled:opacity-50"
              >
                {loading ? 'Generating...' : 'Generate Meal Plan'}
              </button>
            </div>

            {/* Quick Stats */}
            <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
              <h3 className="text-lg font-bold text-gray-800 mb-4">Weekly Stats</h3>
              <div className="space-y-3">
                <div className="flex justify-between items-center">
                  <span className="text-sm text-gray-600">Avg Calories</span>
                  <span className="font-semibold text-gray-800">
                    {dailySummary?.total_calories || 0}/day
                  </span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-sm text-gray-600">Meals Logged</span>
                  <span className="font-semibold text-gray-800">{meals.length}</span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-sm text-gray-600">Goal Progress</span>
                  <span className="font-semibold text-green-600">On Track! 🎯</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}