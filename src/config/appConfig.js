// For Expo, environment variables must be prefixed with EXPO_PUBLIC_
// Access via process.env.EXPO_PUBLIC_*
// In production, all values MUST come from environment variables

// Helper to get required env var with safe fallback
// In production, if env vars are missing, we'll use defaults or enable mock mode
const getRequiredEnv = (key, fallback = null) => {
  const value = process.env[key];
  if (!value && !fallback) {
    if (__DEV__) {
      console.warn(`⚠️  Missing required environment variable: ${key}`);
      // In development, allow fallback for easier setup
      return fallback;
    }
    // In production, log error but don't throw - allow app to use fallbacks or mock mode
    console.error(`❌ Missing required environment variable: ${key}. App may not function correctly.`);
    return fallback || null;
  }
  return value || fallback;
};

export const appConfig = {
  // Set to 'true' to disable Firebase and use mocks, 'false' to enable Firebase
  // Defaults to false (Firebase enabled) if env var not set
  // If Firebase config is missing in production, automatically enable mock mode
  USE_MOCKS: (() => {
    const useMocksEnv = process.env.EXPO_PUBLIC_USE_MOCKS === 'true';
    // If explicitly set to use mocks, honor that
    if (useMocksEnv) return true;
    
    // In production, check if Firebase config exists
    // If not, enable mock mode to prevent crashes
    const hasFirebaseConfig = process.env.EXPO_PUBLIC_FIREBASE_API_KEY && 
                               process.env.EXPO_PUBLIC_FIREBASE_PROJECT_ID;
    
    if (!__DEV__ && !hasFirebaseConfig) {
      console.error('⚠️ Firebase config missing in production. Enabling mock mode.');
      return true;
    }
    
    return false;
  })(),
  
  firebase: {
    // In production, these SHOULD be set via environment variables
    // Fallback values are for development convenience
    // If missing in production, app will use mock mode (see USE_MOCKS above)
    apiKey: getRequiredEnv('EXPO_PUBLIC_FIREBASE_API_KEY', __DEV__ ? 'AIzaSyDocFfiBivKUeUYuoUF5an6TcUO7nWgebU' : ''),
    authDomain: getRequiredEnv('EXPO_PUBLIC_FIREBASE_AUTH_DOMAIN', __DEV__ ? 'clicksilog-9a095.firebaseapp.com' : ''),
    projectId: getRequiredEnv('EXPO_PUBLIC_FIREBASE_PROJECT_ID', __DEV__ ? 'clicksilog-9a095' : ''),
    storageBucket: getRequiredEnv('EXPO_PUBLIC_FIREBASE_STORAGE_BUCKET', __DEV__ ? 'clicksilog-9a095.firebasestorage.app' : ''),
    messagingSenderId: getRequiredEnv('EXPO_PUBLIC_FIREBASE_MESSAGING_SENDER_ID', __DEV__ ? '124998545103' : ''),
    appId: getRequiredEnv('EXPO_PUBLIC_FIREBASE_APP_ID', __DEV__ ? '1:124998545103:web:7ed9728dea16aff1a611ba' : ''),
    measurementId: process.env.EXPO_PUBLIC_FIREBASE_MEASUREMENT_ID || (__DEV__ ? 'G-TDKRT5Y79G' : ''), // Optional: for analytics
    region: process.env.EXPO_PUBLIC_FIREBASE_REGION || 'us-central1' // Cloud Functions region
  },
  
  paymongo: {
    // API keys should be set via environment variables (EXPO_PUBLIC_PAYMONGO_PUBLIC_KEY and EXPO_PUBLIC_PAYMONGO_SECRET_KEY)
    // Never commit actual API keys to the repository
    publicKey: process.env.EXPO_PUBLIC_PAYMONGO_PUBLIC_KEY || '',
    secretKey: process.env.EXPO_PUBLIC_PAYMONGO_SECRET_KEY || ''
  },

  // PIN Lock Configuration
  pinLock: {
    // Auto-lock timeout in minutes (default: 5 minutes)
    // Can be configured in admin settings
    defaultTimeoutMinutes: 5,
    // Minimum timeout in minutes
    minTimeoutMinutes: 1,
    // Maximum timeout in minutes
    maxTimeoutMinutes: 60,
  }
};

