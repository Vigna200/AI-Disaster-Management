import { useEffect, useState } from "react";

import IncidentCard from "../components/IncidentCard";
import { alertsWebSocketUrl, getReports } from "../services/api";

export default function Dashboard() {
  const [reports, setReports] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [liveStatus, setLiveStatus] = useState("connecting");
  const [reconnects, setReconnects] = useState(0);

  useEffect(() => {
    setLoading(true);
    getReports()
      .then(({ data }) => {
        setReports(data);
        setError("");
      })
      .catch(() => setError("Unable to load reports. The API may still be starting."))
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    let socket;
    let retryTimer;
    let closedByComponent = false;

    function connect() {
      setLiveStatus("connecting");
      socket = new WebSocket(alertsWebSocketUrl());
      socket.onopen = () => setLiveStatus("live");
      socket.onerror = () => setLiveStatus("offline");
      socket.onclose = () => {
        if (!closedByComponent) {
          setLiveStatus("reconnecting");
          setReconnects((count) => count + 1);
          retryTimer = window.setTimeout(connect, 2500);
        }
      };
      socket.onmessage = (event) => {
        const message = JSON.parse(event.data);
        if (message.event === "disaster.created") {
          setReports((current) => [message.payload, ...current]);
        }
      };
    }

    connect();

    return () => {
      closedByComponent = true;
      window.clearTimeout(retryTimer);
      if (socket) socket.close();
    };
  }, []);

  const active = reports.length;
  const highSeverity = reports.filter((report) => ["high", "critical"].includes(report.severity)).length;
  const suspicious = reports.filter((report) => report.fraud_status !== "legit").length;

  return (
    <div className="page-grid">
      <section className="summary-band">
        <div>
          <span>Active disasters</span>
          <strong>{active}</strong>
        </div>
        <div>
          <span>High severity</span>
          <strong>{highSeverity}</strong>
        </div>
        <div>
          <span>Alerts for review</span>
          <strong>{suspicious}</strong>
        </div>
        <div>
          <span>Event stream</span>
          <strong className={liveStatus === "live" ? "live-text" : "offline-text"}>{liveStatus}</strong>
          {reconnects ? <small>{reconnects} reconnect attempt{reconnects > 1 ? "s" : ""}</small> : null}
        </div>
      </section>
      <section>
        <div className="section-head">
          <h1>Response Dashboard</h1>
          <p>Live incident assessments, fraud status, and suggested response actions.</p>
        </div>
        <div className="incident-list">
          {loading ? (
            <p className="empty-state">Loading reports...</p>
          ) : error ? (
            <p className="error-panel">{error}</p>
          ) : reports.length ? (
            reports.slice(0, 6).map((report) => <IncidentCard key={report.id} incident={report} />)
          ) : (
            <p className="empty-state">No reports yet. Submit a report to start the workflow.</p>
          )}
        </div>
      </section>
    </div>
  );
}
