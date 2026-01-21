import api from './api';

const chatService = {
  // Send message to AI
  sendMessage: async (message) => {
    try {
      const response = await api.post('/chat/send-message', { message });
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to send message');
    }
  },

  // Get chat history
  getChatHistory: async (limit = 50) => {
    try {
      const response = await api.get('/chat/history', {
        params: { limit },
      });
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to fetch chat history');
    }
  },
};

export default chatService;