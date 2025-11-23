import { registerRootComponent } from 'expo';
import { LogBox } from 'react-native';
import App from './App';
import { setupGlobalErrorHandler } from './src/utils/errorHandler';
import 'react-native-get-random-values';

// Configure LogBox - show errors in dev, hide in production
if (__DEV__) {
  // In development, show all logs for debugging
  LogBox.ignoreAllLogs(false);
} else {
  // In production, ignore all logs for better performance
  LogBox.ignoreAllLogs(true);
}

// Setup global error handler with safe fallbacks
setupGlobalErrorHandler();

registerRootComponent(App);


