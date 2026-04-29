import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import { getInteractions, createInteraction, updateInteraction, deleteInteraction } from '../../services/api';

// Async thunks
export const fetchInteractions = createAsyncThunk(
  'interactions/fetchInteractions',
  async ({ skip = 0, limit = 100 } = {}, { rejectWithValue }) => {
    try {
      const response = await getInteractions(skip, limit);
      return response;
    } catch (error) {
      return rejectWithValue(error.message);
    }
  }
);

export const createNewInteraction = createAsyncThunk(
  'interactions/createInteraction',
  async (interactionData, { rejectWithValue }) => {
    try {
      const response = await createInteraction(interactionData);
      return response;
    } catch (error) {
      return rejectWithValue(error.message);
    }
  }
);

export const updateExistingInteraction = createAsyncThunk(
  'interactions/updateInteraction',
  async ({ id, interactionData }, { rejectWithValue }) => {
    try {
      const response = await updateInteraction(id, interactionData);
      return response;
    } catch (error) {
      return rejectWithValue(error.message);
    }
  }
);

export const deleteExistingInteraction = createAsyncThunk(
  'interactions/deleteInteraction',
  async (id, { rejectWithValue }) => {
    try {
      await deleteInteraction(id);
      return id;
    } catch (error) {
      return rejectWithValue(error.message);
    }
  }
);

const initialState = {
  interactions: [],
  loading: false,
  error: null,
  currentPage: 0,
  totalPages: 0,
};

const interactionsSlice = createSlice({
  name: 'interactions',
  initialState,
  reducers: {
    clearError: (state) => {
      state.error = null;
    },
    resetInteractions: (state) => {
      state.interactions = [];
      state.currentPage = 0;
      state.totalPages = 0;
    },
  },
  extraReducers: (builder) => {
    builder
      // Fetch interactions
      .addCase(fetchInteractions.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchInteractions.fulfilled, (state, action) => {
        state.loading = false;
        state.interactions = action.payload;
      })
      .addCase(fetchInteractions.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })
      
      // Create interaction
      .addCase(createNewInteraction.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(createNewInteraction.fulfilled, (state, action) => {
        state.loading = false;
        state.interactions.unshift(action.payload);
      })
      .addCase(createNewInteraction.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })
      
      // Update interaction
      .addCase(updateExistingInteraction.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(updateExistingInteraction.fulfilled, (state, action) => {
        state.loading = false;
        const index = state.interactions.findIndex(
          (interaction) => interaction.id === action.payload.id
        );
        if (index !== -1) {
          state.interactions[index] = action.payload;
        }
      })
      .addCase(updateExistingInteraction.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })
      
      // Delete interaction
      .addCase(deleteExistingInteraction.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(deleteExistingInteraction.fulfilled, (state, action) => {
        state.loading = false;
        state.interactions = state.interactions.filter(
          (interaction) => interaction.id !== action.payload
        );
      })
      .addCase(deleteExistingInteraction.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      });
  },
});

export const { clearError, resetInteractions } = interactionsSlice.actions;

export default interactionsSlice.reducer;
