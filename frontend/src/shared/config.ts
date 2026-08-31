export const config = {
  API_BASE_URL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
  API_V1_PREFIX: '/api/v1',
  APP_NAME: 'Portal de Indicadores Metropolitanos',
  VERSION: '1.0.0',
  VITE_ENABLE_MOCK_API: import.meta.env.VITE_ENABLE_MOCK_API || 'false',
};

export const apiConfig = {
  baseURL: `${config.API_BASE_URL}${config.API_V1_PREFIX}`,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
};
