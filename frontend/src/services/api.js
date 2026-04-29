import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Chat endpoint
export const sendMessage = async (message) => {
  try {
    const response = await api.post('/chat', { message });
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.detail || 'Failed to send message');
  }
};

// Interaction endpoints
export const getInteractions = async (skip = 0, limit = 100) => {
  try {
    const response = await api.get(`/interactions?skip=${skip}&limit=${limit}`);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.detail || 'Failed to fetch interactions');
  }
};

export const getInteractionsByHCP = async (hcpName, skip = 0, limit = 100) => {
  try {
    const response = await api.get(`/interactions/hcp/${encodeURIComponent(hcpName)}?skip=${skip}&limit=${limit}`);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.detail || 'Failed to fetch HCP interactions');
  }
};

export const createInteraction = async (interactionData) => {
  try {
    const response = await api.post('/interaction', interactionData);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.detail || 'Failed to create interaction');
  }
};

export const updateInteraction = async (id, interactionData) => {
  try {
    const response = await api.put(`/interaction/${id}`, interactionData);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.detail || 'Failed to update interaction');
  }
};

export const deleteInteraction = async (id) => {
  try {
    const response = await api.delete(`/interaction/${id}`);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.detail || 'Failed to delete interaction');
  }
};
