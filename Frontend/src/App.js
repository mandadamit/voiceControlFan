import React, { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [fan, setFan] = useState({ status: "OFF", speed: 0 });

  const fetchStatus = async () => {
    try {
      const res = await fetch("http://127.0.0.1:8000/fan/status");
      const data = await res.json();
      setFan(data);
    } catch (err) {
      console.error(err);
    }
  };

  useEffect(() => {
    fetchStatus();
    const interval = setInterval(fetchStatus, 1000);
    return () => clearInterval(interval);
  }, []);

  const turnOn = () => {
    fetch("http://127.0.0.1:8000/fan/on", { method: "POST" }).then(fetchStatus);
  };

  const turnOff = () => {
    fetch("http://127.0.0.1:8000/fan/off", { method: "POST" }).then(fetchStatus);
  };

  const getSpeed = () => {
    if (fan.status === "OFF") return "0s";
    return `${6 - fan.speed}s`;
  };

  return (
    <div className="app">
      <div className="card">
        <h1 className="title">🌀 Smart Fan</h1>

        <div
          className="fan"
          style={{
            animationDuration: getSpeed(),
            animationPlayState: fan.status === "OFF" ? "paused" : "running"
          }}
        >
          <div className="blade"></div>
          <div className="blade"></div>
          <div className="blade"></div>
        </div>

        <div className="info">
          <h2>
            Status: <span className={fan.status === "ON" ? "on" : "off"}>{fan.status}</span>
          </h2>
          <h3>Speed: {fan.speed}</h3>
        </div>

        <div className="buttons">
          <button className="btn on-btn" onClick={turnOn}>
            Turn ON
          </button>
          <button className="btn off-btn" onClick={turnOff}>
            Turn OFF
          </button>
        </div>
      </div>
    </div>
  );
}

export default App;