/**
 * Centralized API configuration for ICFP frontend
 */

export const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export const API_TIMEOUT = 10000; // 10 seconds

export const API_RETRY_ATTEMPTS = 3;

export const API_RETRY_DELAY = 1000; // 1 second

/**
 * Helper function to fetch with timeout and retry logic
 */
export async function fetchWithRetry(
  url: string,
  options: RequestInit = {},
  retries: number = API_RETRY_ATTEMPTS
): Promise<Response> {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), API_TIMEOUT);

  try {
    const response = await fetch(url, {
      ...options,
      signal: controller.signal,
    });

    clearTimeout(timeoutId);

    if (!response.ok && retries > 0) {
      // Retry on server errors (5xx) with exponential backoff
      if (response.status >= 500) {
        await new Promise(resolve => setTimeout(resolve, API_RETRY_DELAY * (API_RETRY_ATTEMPTS - retries + 1)));
        return fetchWithRetry(url, options, retries - 1);
      }
    }

    return response;
  } catch (error) {
    clearTimeout(timeoutId);

    if (retries > 0) {
      // Retry on network errors
      await new Promise(resolve => setTimeout(resolve, API_RETRY_DELAY * (API_RETRY_ATTEMPTS - retries + 1)));
      return fetchWithRetry(url, options, retries - 1);
    }

    throw error;
  }
}

/**
 * Get health check URL for the backend
 */
export function getHealthCheckUrl(): string {
  return `${API_BASE_URL}/health`;
}
