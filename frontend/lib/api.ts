// API Configuration
export const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

// API Endpoints
export const ENDPOINTS = {
  PREDICT_CONVERSION: '/predict-conversion',
  PREDICT_ETA: '/predict-eta',
  WAREHOUSE_NETWORK: '/warehouse-network',
  DASHBOARD_METRICS: '/dashboard-metrics',
};

// Helper function to make API calls
export async function fetchAPI<T>(
  endpoint: string,
  options?: RequestInit
): Promise<T> {
  const url = `${API_BASE_URL}${endpoint}`;
  const defaultOptions: RequestInit = {
    headers: {
      'Content-Type': 'application/json',
    },
  };

  try {
    const response = await fetch(url, { ...defaultOptions, ...options });
    if (!response.ok) {
      throw new Error(`API Error: ${response.statusText}`);
    }
    return await response.json();
  } catch (error) {
    console.error('[v0] API Call failed:', error);
    throw error;
  }
}
