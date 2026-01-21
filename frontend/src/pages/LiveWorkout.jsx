import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { startWorkout, endWorkout, addExerciseToWorkout } from '../services/workoutService';

export default function LiveWorkout() {
  const navigate = useNavigate();
  const [isWorkoutActive, setIsWorkoutActive] = useState(false);
  const [currentWorkout, setCurrentWorkout] = useState(null);
  const [selectedExercise, setSelectedExercise] = useState('');
  const [reps, setReps] = useState('');
  const [sets, setSets] = useState('');
  const [duration, setDuration] = useState(0);
  const [timerInterval, setTimerInterval] = useState(null);
  const [loading, setLoading] = useState(false);

  const exercises = [
    'Push-ups', 'Squats', 'Pull-ups', 'Deadlifts', 'Bench Press',
    'Lunges', 'Plank', 'Burpees', 'Running', 'Cycling'
  ];

  const handleStartWorkout = async () => {
    if (!selectedExercise) {
      alert('Please select an exercise first!');
      return;
    }

    try {
      setLoading(true);
      const workout = await startWorkout({
        workout_type: selectedExercise
      });
      
      setCurrentWorkout(workout);
      setIsWorkoutActive(true);
      
      // Start timer
      const interval = setInterval(() => {
        setDuration(prev => prev + 1);
      }, 1000);
      setTimerInterval(interval);
      
      alert('Workout started successfully!');
    } catch (err) {
      console.error('Failed to start workout:', err);
      alert('Failed to start workout: ' + err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleAddExercise = async () => {
    if (!currentWorkout) {
      alert('No active workout!');
      return;
    }

    if (!reps || !sets) {
      alert('Please enter reps and sets!');
      return;
    }

    try {
      await addExerciseToWorkout(currentWorkout.id, {
        exercise_name: selectedExercise,
        reps: parseInt(reps),
        sets: parseInt(sets),
        weight: 0,
        duration_seconds: duration,
        form_score: 85,
        feedback: 'Good form!'
      });
      
      alert('Exercise added successfully!');
      setReps('');
      setSets('');
    } catch (err) {
      console.error('Failed to add exercise:', err);
      alert('Failed to add exercise: ' + err.message);
    }
  };

  const handleEndWorkout = async () => {
    if (!currentWorkout) {
      alert('No active workout!');
      return;
    }

    try {
      setLoading(true);
      await endWorkout(currentWorkout.id);
      
      // Clear timer
      if (timerInterval) {
        clearInterval(timerInterval);
      }
      
      setIsWorkoutActive(false);
      setCurrentWorkout(null);
      setDuration(0);
      setSelectedExercise('');
      
      alert('Workout ended successfully!');
      navigate('/workout-history');
    } catch (err) {
      console.error('Failed to end workout:', err);
      alert('Failed to end workout: ' + err.message);
    } finally {
      setLoading(false);
    }
  };

  const formatTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
  };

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
              <h1 className="text-xl font-bold text-gray-800">Live Workout</h1>
            </div>
            <Link to="/dashboard" className="px-4 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition">
              Back to Dashboard
            </Link>
          </div>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Camera Feed */}
          <div className="lg:col-span-2">
            <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
              <h2 className="text-lg font-bold text-gray-800 mb-4">AI Camera Tracking</h2>
              
              {/* Camera Placeholder */}
              <div className="bg-gray-900 rounded-lg aspect-video flex items-center justify-center mb-4">
                <div className="text-center">
                  <svg className="w-20 h-20 text-gray-600 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z" />
                  </svg>
                  <p className="text-gray-400 text-sm">Camera feed will appear here</p>
                  <p className="text-gray-500 text-xs mt-1">Enable camera to start tracking</p>
                </div>
              </div>

              {/* Live Stats */}
              {isWorkoutActive && (
                <div className="grid grid-cols-4 gap-4">
                  <div className="bg-blue-50 rounded-lg p-4 text-center">
                    <p className="text-2xl font-bold text-blue-600">{reps || 0}</p>
                    <p className="text-xs text-gray-600">Reps</p>
                  </div>
                  <div className="bg-green-50 rounded-lg p-4 text-center">
                    <p className="text-2xl font-bold text-green-600">{sets || 0}</p>
                    <p className="text-xs text-gray-600">Sets</p>
                  </div>
                  <div className="bg-orange-50 rounded-lg p-4 text-center">
                    <p className="text-2xl font-bold text-orange-600">{currentWorkout?.total_calories || 0}</p>
                    <p className="text-xs text-gray-600">Calories</p>
                  </div>
                  <div className="bg-purple-50 rounded-lg p-4 text-center">
                    <p className="text-2xl font-bold text-purple-600">{formatTime(duration)}</p>
                    <p className="text-xs text-gray-600">Time</p>
                  </div>
                </div>
              )}
            </div>

            {/* Form Feedback */}
            <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mt-6">
              <h3 className="text-lg font-bold text-gray-800 mb-4">AI Form Analysis</h3>
              <div className="bg-green-50 border border-green-200 rounded-lg p-4">
                <div className="flex items-start space-x-3">
                  <svg className="w-6 h-6 text-green-600 mt-0.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                  <div>
                    <p className="font-semibold text-green-800 mb-1">Excellent Form! 💪</p>
                    <p className="text-sm text-green-700">Keep your back straight and core engaged. You're doing great!</p>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Control Panel */}
          <div className="space-y-6">
            {/* Exercise Selection */}
            <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
              <h3 className="text-lg font-bold text-gray-800 mb-4">Select Exercise</h3>
              <select
                value={selectedExercise}
                onChange={(e) => setSelectedExercise(e.target.value)}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none mb-4"
                disabled={isWorkoutActive}
              >
                <option value="">Choose an exercise</option>
                {exercises.map((ex) => (
                  <option key={ex} value={ex}>{ex}</option>
                ))}
              </select>

              {!isWorkoutActive ? (
                <button
                  onClick={handleStartWorkout}
                  disabled={!selectedExercise || loading}
                  className="w-full bg-gradient-to-r from-green-500 to-emerald-600 text-white py-3 rounded-lg font-semibold hover:from-green-600 hover:to-emerald-700 transition disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  {loading ? 'Starting...' : 'Start Workout'}
                </button>
              ) : (
                <button
                  onClick={handleEndWorkout}
                  disabled={loading}
                  className="w-full bg-gradient-to-r from-red-500 to-pink-600 text-white py-3 rounded-lg font-semibold hover:from-red-600 hover:to-pink-700 transition disabled:opacity-50"
                >
                  {loading ? 'Ending...' : 'End Workout'}
                </button>
              )}
            </div>

            {/* Add Exercise Form (only show when workout is active) */}
            {isWorkoutActive && (
              <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
                <h3 className="text-lg font-bold text-gray-800 mb-4">Log Exercise</h3>
                <div className="space-y-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Reps</label>
                    <input
                      type="number"
                      value={reps}
                      onChange={(e) => setReps(e.target.value)}
                      className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none"
                      placeholder="e.g., 10"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Sets</label>
                    <input
                      type="number"
                      value={sets}
                      onChange={(e) => setSets(e.target.value)}
                      className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none"
                      placeholder="e.g., 3"
                    />
                  </div>
                  <button
                    onClick={handleAddExercise}
                    className="w-full bg-indigo-600 text-white py-2 rounded-lg font-semibold hover:bg-indigo-700 transition"
                  >
                    Add Exercise
                  </button>
                </div>
              </div>
            )}

            {/* Current Session Stats */}
            <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
              <h3 className="text-lg font-bold text-gray-800 mb-4">Session Stats</h3>
              <div className="space-y-3">
                <div className="flex justify-between items-center">
                  <span className="text-gray-600">Exercise:</span>
                  <span className="font-semibold text-gray-800">{selectedExercise || 'None'}</span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-gray-600">Duration:</span>
                  <span className="font-semibold text-gray-800">{formatTime(duration)}</span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-gray-600">Form Score:</span>
                  <span className="font-semibold text-green-600">95%</span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-gray-600">Status:</span>
                  <span className={`px-3 py-1 rounded-full text-xs font-semibold ${isWorkoutActive ? 'bg-green-100 text-green-600' : 'bg-gray-100 text-gray-600'}`}>
                    {isWorkoutActive ? 'Active' : 'Inactive'}
                  </span>
                </div>
              </div>
            </div>

            {/* Quick Tips */}
            <div className="bg-gradient-to-br from-indigo-500 to-purple-600 rounded-xl shadow-sm p-6 text-white">
              <h3 className="text-lg font-bold mb-3">💡 Quick Tips</h3>
              <ul className="space-y-2 text-sm">
                <li className="flex items-start space-x-2">
                  <span>•</span>
                  <span>Ensure good lighting for better tracking</span>
                </li>
                <li className="flex items-start space-x-2">
                  <span>•</span>
                  <span>Keep your full body visible in frame</span>
                </li>
                <li className="flex items-start space-x-2">
                  <span>•</span>
                  <span>Follow the AI feedback for best results</span>
                </li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}