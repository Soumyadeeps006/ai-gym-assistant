import api from './api';

const analyticsService = {
  // Get weekly analytics
  getWeeklyAnalytics: async () => {
    try {
      const response = await api.get('/analytics/weekly');
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to fetch weekly analytics');
    }
  },

  // Get habit prediction
  getHabitPrediction: async () => {
    try {
      const response = await api.get('/analytics/prediction');
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to fetch habit prediction');
    }
  },

  // Get performance report
  getPerformanceReport: async () => {
    try {
      const response = await api.get('/analytics/report');
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to fetch performance report');
    }
  },

  // Get user stats (for dashboard)
  getUserStats: async () => {
    try {
      const response = await api.get('/users/stats');
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to fetch user stats');
    }
  },
};

export default analyticsService;