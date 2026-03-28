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

  // 🔥 Speed → animation duration (lower = faster)
  const getSpeed = () => {
    if (fan.status === "OFF") return "0s";
    return `${6 - fan.speed}s`; // speed 5 = fastest
  };

  return (
    <div className="container">
      <h1>🌀 Smart Fan</h1>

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

      <h2>Status: {fan.status}</h2>
      <h3>Speed: {fan.speed}</h3>

      <button onClick={turnOn}>ON</button>
      <button onClick={turnOff}>OFF</button>
    </div>
  );
}

export default App;