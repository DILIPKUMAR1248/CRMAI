import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import { sendMessage } from '../../services/api';

// Async thunk for sending messages
export const sendChatMessage = createAsyncThunk(
  'chat/sendMessage',
  async (message, { rejectWithValue }) => {
    try {
      const response = await sendMessage(message);
      return {
        userMessage: message,
        aiResponse: response.response,
        interaction: response.interaction,
      };
    } catch (error) {
      return rejectWithValue(error.message);
    }
  }
);

const initialState = {
  messages: [],
  loading: false,
  error: null,
};

const chatSlice = createSlice({
  name: 'chat',
  initialState,
  reducers: {
    clearMessages: (state) => {
      state.messages = [];
    },
    clearError: (state) => {
      state.error = null;
    },
    addMessage: (state, action) => {
      state.messages.push(action.payload);
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(sendChatMessage.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(sendChatMessage.fulfilled, (state, action) => {
        state.loading = false;
        // Add user message
        state.messages.push({
          id: Date.now(),
          type: 'user',
          content: action.payload.userMessage,
          timestamp: new Date().toISOString(),
        });
        // Add AI response
        state.messages.push({
          id: Date.now() + 1,
          type: 'ai',
          content: action.payload.aiResponse,
          timestamp: new Date().toISOString(),
          interaction: action.payload.interaction,
        });
      })
      .addCase(sendChatMessage.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
        // Add error message to chat
        state.messages.push({
          id: Date.now(),
          type: 'error',
          content: `Error: ${action.payload}`,
          timestamp: new Date().toISOString(),
        });
      });
  },
});

export const { clearMessages, clearError, addMessage } = chatSlice.actions;

export default chatSlice.reducer;
