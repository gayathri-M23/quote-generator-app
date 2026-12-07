import React, { useState, useEffect } from 'react';
import './App.css';

function App() {
  const [currentQuote, setCurrentQuote] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [errorMsg, setErrorMsg] = useState(null);

  const fetchQuote = async () => {
    setLoading(true);
    setErrorMsg(null);
    try {
      const response = await fetch('http://localhost:5000/api/quote');
      const data = await response.json();
      
      if (!data.success) {
        setErrorMsg(data.message);
      }
      setCurrentQuote(data.current);
      setHistory(data.history);
    } catch (err) {
      setErrorMsg('Failed to connect to the backend server.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchQuote();
  }, []);

  return (
    <div className="container">
      <header>
        <h1>Quote Generator with History</h1>
        <p>Fetch random quotes, save them to SQLite, and view your history.</p>
      </header>

      {errorMsg && <div className="alert error">{errorMsg}</div>}

      <section className="card current-quote-section">
        <h2>Current Quote</h2>
        {loading && <p className="loading">Fetching new quote...</p>}
        {currentQuote && !loading ? (
          <blockquote>
            <p className="quote-text">"{currentQuote.text}"</p>
            <cite className="quote-author">— {currentQuote.author}</cite>
            <span className="timestamp">Fetched at: {currentQuote.fetched_at}</span>
          </blockquote>
        ) : (!loading && <p>No quotes found.</p>)}

        <button onClick={fetchQuote} disabled={loading} className="btn-primary">
          {loading ? 'Loading...' : 'Generate New Quote'}
        </button>
      </section>

      <section className="card history-section">
        <h2>Quote History (Last 10)</h2>
        {history.length === 0 ? (
          <p>No history available yet.</p>
        ) : (
          <div className="table-responsive">
            <table>
              <thead>
                <tr>
                  <th>#</th>
                  <th>Quote</th>
                  <th>Author</th>
                  <th>Fetched At</th>
                </tr>
              </thead>
              <tbody>
                {history.map((item, index) => (
                  <tr key={index}>
                    <td>{index + 1}</td>
                    <td>{item.text}</td>
                    <td>{item.author}</td>
                    <td>{item.fetched_at}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  );
}

export default App;