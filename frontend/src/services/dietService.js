import api from './api';

const dietService = {
  // Generate AI diet plan
  generateDietPlan: async (preferences = {}) => {
    try {
      const response = await api.post('/diet/generate-plan', preferences);
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to generate diet plan');
    }
  },

  // Get current active diet plan
  getCurrentPlan: async () => {
    try {
      const response = await api.get('/diet/current-plan');
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to fetch diet plan');
    }
  },

  // Log a meal
  logMeal: async (mealData) => {
    try {
      const response = await api.post('/diet/log-meal', mealData);
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to log meal');
    }
  },

  // Get meal logs
  getMealLogs: async (startDate = null, endDate = null) => {
    try {
      const params = {};
      if (startDate) params.start_date = startDate;
      if (endDate) params.end_date = endDate;

      const response = await api.get('/diet/meal-logs', { params });
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to fetch meal logs');
    }
  },

  // Get daily nutrition summary
  getDailySummary: async (date = null) => {
    try {
      const params = date ? { date } : {};
      const response = await api.get('/diet/daily-summary', { params });
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to fetch daily summary');
    }
  },

  // Delete meal log
  deleteMealLog: async (mealLogId) => {
    try {
      const response = await api.delete(`/diet/meal-logs/${mealLogId}`);
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to delete meal log');
    }
  },
};

export default dietService;