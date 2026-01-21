import api from './api';

const workoutService = {
  // Start a new workout session
  startWorkout: async () => {
    try {
      const response = await api.post('/workouts/start');
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to start workout');
    }
  },

  // End workout session
  endWorkout: async (workoutId, data = {}) => {
    try {
      const response = await api.post(`/workouts/${workoutId}/end`, data);
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to end workout');
    }
  },

  // Add exercise to workout
  addExercise: async (workoutId, exerciseData) => {
    try {
      const response = await api.post(`/workouts/${workoutId}/exercises`, exerciseData);
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to add exercise');
    }
  },

  // Get workout history
  getWorkoutHistory: async (skip = 0, limit = 20) => {
    try {
      const response = await api.get('/workouts/history', {
        params: { skip, limit },
      });
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to fetch workout history');
    }
  },

  // Get specific workout
  getWorkout: async (workoutId) => {
    try {
      const response = await api.get(`/workouts/${workoutId}`);
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to fetch workout');
    }
  },

  // Delete workout
  deleteWorkout: async (workoutId) => {
    try {
      const response = await api.delete(`/workouts/${workoutId}`);
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to delete workout');
    }
  },
};

export default workoutService;