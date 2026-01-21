import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { getWeeklyStats, getPrediction } from '../services/analyticsService';
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';

export default function Analytics() {
  const [weeklyData, setWeeklyData] = useState([]);
  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadAnalytics();
  }, []);

  const loadAnalytics = async () => {
    try {
      setLoading(true);
      
      // Get weekly stats
      const weekly = await getWeeklyStats();
      
      // Transform data for charts
      const chartData = weekly.days?.map(day => ({
        day: new Date(day.date).toLocaleDateString('en-US', { weekday: 'short' }),
        workouts: day.workout_count || 0,
        calories: day.total_calories || 0,
      })) || [];
      
      setWeeklyData(chartData);
      
      // Get prediction
      try {
        const pred = await getPrediction();
        setPrediction(pred);
      } catch (err) {
        console.log('Prediction not available:', err);
      }
      
    } catch (err) {
      console.error('Failed to load analytics:', err);
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  // Mock exercise distribution (can be enhanced with real data later)
  const exerciseDistribution = [
    { name: 'Strength', value: 45, color: '#6366f1' },
    { name: 'Cardio', value: 30, color: '#f59e0b' },
    { name: 'Flexibility', value: 15, color: '#10b981' },
    { name: 'Other', value: 10, color: '#8b5cf6' },
  ];

  // Mock progress data (can be enhanced with real data later)
  const progressData = [
    { week: 'W1', weight: 75, muscle: 45 },
    { week: 'W2', weight: 74.5, muscle: 45.5 },
    { week: 'W3', weight: 74, muscle: 46 },
    { week: 'W4', weight: 73.5, muscle: 46.5 },
  ];

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading analytics...</p>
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
              <h1 className="text-xl font-bold text-gray-800">Analytics & Insights</h1>
            </div>
            <Link to="/dashboard" className="px-4 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition">
              Dashboard
            </Link>
          </div>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {error && (
          <div className="bg-red-50 border border-red-200 rounded-lg p-4 mb-6">
            <p className="text-red-600">Error: {error}</p>
          </div>
        )}

        {/* Summary Cards */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <div className="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
            <div className="flex items-center justify-between mb-2">
              <div className="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center">
                <svg className="w-5 h-5 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
                </svg>
              </div>
              <span className="text-green-600 text-sm font-semibold">+12%</span>
            </div>
            <p className="text-2xl font-bold text-gray-800">
              {weeklyData.reduce((sum, day) => sum + day.workouts, 0)}
            </p>
            <p className="text-sm text-gray-600">Total Workouts</p>
          </div>

          <div className="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
            <div className="flex items-center justify-between mb-2">
              <div className="w-10 h-10 bg-orange-100 rounded-lg flex items-center justify-center">
                <svg className="w-5 h-5 text-orange-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17.657 18.657A8 8 0 016.343 7.343S7 9 9 10c0-2 .5-5 2.986-7C14 5 16.09 5.777 17.656 7.343A7.975 7.975 0 0120 13a7.975 7.975 0 01-2.343 5.657z" />
                </svg>
              </div>
              <span className="text-green-600 text-sm font-semibold">+8%</span>
            </div>
            <p className="text-2xl font-bold text-gray-800">
              {weeklyData.reduce((sum, day) => sum + day.calories, 0)}
            </p>
            <p className="text-sm text-gray-600">Calories Burned</p>
          </div>

          <div className="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
            <div className="flex items-center justify-between mb-2">
              <div className="w-10 h-10 bg-purple-100 rounded-lg flex items-center justify-center">
                <svg className="w-5 h-5 text-purple-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
              <span className="text-green-600 text-sm font-semibold">+5%</span>
            </div>
            <p className="text-2xl font-bold text-gray-800">
              {Math.round(weeklyData.reduce((sum, day) => sum + (day.workouts * 45), 0) / 60)}h
            </p>
            <p className="text-sm text-gray-600">Total Time</p>
          </div>

          <div className="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
            <div className="flex items-center justify-between mb-2">
              <div className="w-10 h-10 bg-green-100 rounded-lg flex items-center justify-center">
                <svg className="w-5 h-5 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
              <span className="text-green-600 text-sm font-semibold">+3%</span>
            </div>
            <p className="text-2xl font-bold text-gray-800">
              {prediction?.habit_score ? Math.round(prediction.habit_score) : 91}%
            </p>
            <p className="text-sm text-gray-600">Consistency Score</p>
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
          {/* Weekly Activity */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <h3 className="text-lg font-bold text-gray-800 mb-4">Weekly Activity</h3>
            {weeklyData.length > 0 ? (
              <ResponsiveContainer width="100%" height={250}>
                <BarChart data={weeklyData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="day" />
                  <YAxis />
                  <Tooltip />
                  <Bar dataKey="workouts" fill="#6366f1" radius={[8, 8, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            ) : (
              <div className="h-64 flex items-center justify-center text-gray-500">
                No workout data available for this week
              </div>
            )}
          </div>

          {/* Calories Trend */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <h3 className="text-lg font-bold text-gray-800 mb-4">Calories Burned</h3>
            {weeklyData.length > 0 ? (
              <ResponsiveContainer width="100%" height={250}>
                <LineChart data={weeklyData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="day" />
                  <YAxis />
                  <Tooltip />
                  <Line type="monotone" dataKey="calories" stroke="#f59e0b" strokeWidth={3} />
                </LineChart>
              </ResponsiveContainer>
            ) : (
              <div className="h-64 flex items-center justify-center text-gray-500">
                No calorie data available for this week
              </div>
            )}
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
          {/* Exercise Distribution */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <h3 className="text-lg font-bold text-gray-800 mb-4">Exercise Distribution</h3>
            <ResponsiveContainer width="100%" height={250}>
              <PieChart>
                <Pie
                  data={exerciseDistribution}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={90}
                  paddingAngle={5}
                  dataKey="value"
                >
                  {exerciseDistribution.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
            <div className="grid grid-cols-2 gap-3 mt-4">
              {exerciseDistribution.map((item) => (
                <div key={item.name} className="flex items-center space-x-2">
                  <div className="w-3 h-3 rounded-full" style={{ backgroundColor: item.color }}></div>
                  <span className="text-sm text-gray-600">{item.name} ({item.value}%)</span>
                </div>
              ))}
            </div>
          </div>

          {/* Progress Over Time */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <h3 className="text-lg font-bold text-gray-800 mb-4">Body Composition</h3>
            <ResponsiveContainer width="100%" height={250}>
              <LineChart data={progressData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="week" />
                <YAxis />
                <Tooltip />
                <Line type="monotone" dataKey="weight" stroke="#ef4444" strokeWidth={2} name="Weight (kg)" />
                <Line type="monotone" dataKey="muscle" stroke="#10b981" strokeWidth={2} name="Muscle (kg)" />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* AI Insights */}
        <div className="bg-gradient-to-br from-indigo-500 to-purple-600 rounded-xl shadow-sm p-6 text-white">
          <h3 className="text-lg font-bold mb-4">🤖 AI Insights & Predictions</h3>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="bg-white/10 rounded-lg p-4">
              <p className="text-sm text-white/80 mb-1">Habit Score</p>
              <p className="text-2xl font-bold">
                {prediction?.habit_score ? Math.round(prediction.habit_score) : 92}%
              </p>
              <p className="text-xs text-white/70 mt-1">
                {prediction?.habit_score > 80 ? 'Excellent consistency!' : 'Keep it up!'}
              </p>
            </div>
            <div className="bg-white/10 rounded-lg p-4">
              <p className="text-sm text-white/80 mb-1">Predicted Next</p>
              <p className="text-2xl font-bold">
                {prediction?.prediction || 'Active'}
              </p>
              <p className="text-xs text-white/70 mt-1">
                {prediction?.confidence ? `${Math.round(prediction.confidence * 100)}% confidence` : 'Based on patterns'}
              </p>
            </div>
            <div className="bg-white/10 rounded-lg p-4">
              <p className="text-sm text-white/80 mb-1">Goal Progress</p>
              <p className="text-2xl font-bold">78%</p>
              <p className="text-xs text-white/70 mt-1">On track to reach goal</p>
            </div>
          </div>
          <div className="mt-4 p-4 bg-white/10 rounded-lg">
            <p className="text-sm">
              💡 <strong>Pro Tip:</strong> {prediction?.recommendations || "You're most consistent during weekdays. Try scheduling your toughest workouts then for maximum results."}
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}