import { Navigate } from 'react-router-dom';
export default function ProtectedRoute({ children }) {
  return localStorage.getItem('smc_token') ? children : <Navigate to="/login" replace />;
}
