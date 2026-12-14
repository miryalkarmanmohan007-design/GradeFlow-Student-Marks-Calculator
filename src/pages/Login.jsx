import { useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { apiRequest } from '../lib/api';

export default function Login() {
  const [email, setEmail] = useState(''); const [password, setPassword] = useState(''); const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate(); const location = useLocation();

  async function submit(e) {
    e.preventDefault(); setError(''); setLoading(true);
    try {
      const data = await apiRequest('/auth/login', {
        method: 'POST',
        body: JSON.stringify({ email: email.trim().toLowerCase(), password })
      });
      localStorage.setItem('smc_token', data.token);
      localStorage.setItem('smc_session', JSON.stringify(data.user));
      navigate('/dashboard', { replace: true });
    } catch (err) { setError(err.message); }
    finally { setLoading(false); }
  }

  return <main className="auth-shell"><section className="auth-side"><div className="auth-logo">✦ GradeFlow</div><div><span className="eyebrow light">LEARN • GROW • ACHIEVE</span><h1>Your grades. Your growth. Your journey.</h1><p>A beautiful, simple space to calculate results and stay motivated every step of the way.</p><div className="side-stats"><span>✧ 5 Subjects</span><span>✧ Grade insights</span><span>✧ Saved history</span></div></div><small>Small steps. Big achievements.</small></section><section className="auth-form-wrap"><form className="auth-card" onSubmit={submit}><span className="eyebrow">WELCOME BACK</span><h2>Log in to GradeFlow</h2><p className="muted">Pick up right where you left off.</p>{location.state?.message && <div className="success">{location.state.message}</div>}<label>Email address<input type="email" required placeholder="you@example.com" value={email} onChange={e => setEmail(e.target.value)} /></label><label>Password<input type="password" required placeholder="Enter your password" value={password} onChange={e => setPassword(e.target.value)} /></label>{error && <div className="error" role="alert">{error}</div>}<button className="primary full" disabled={loading}>{loading ? 'Logging in...' : 'Log in →'}</button><p className="auth-bottom">Don't have an account? <Link to="/signup">Sign up for free</Link></p></form></section></main>;
}
