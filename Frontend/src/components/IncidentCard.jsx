export default function IncidentCard({ incident }) {
  if (!incident) return null;

  const plan = incident.resource_plan || {};
  const timings = incident.agent_timings || {};

  return (
    <article className="incident-card">
      <div className="card-head">
        <div>
          <p className="eyebrow">{incident.location || "Unknown location"}</p>
          <h3>{incident.disaster_type || "Disaster"} report</h3>
        </div>
        <span className={`status-pill ${incident.severity}`}>{incident.severity}</span>
      </div>
      <div className="metrics-grid">
        <div>
          <span>Affected</span>
          <strong>{incident.affected_estimate || "N/A"}</strong>
        </div>
        <div>
          <span>Fraud score</span>
          <strong>{incident.fraud_score}</strong>
        </div>
        <div>
          <span>Status</span>
          <strong>{incident.fraud_status || "legit"}</strong>
        </div>
      </div>
      <p className="guidelines">{incident.rag_guidelines}</p>
      <div className="resource-list">
        {Object.entries(plan).map(([key, value]) => (
          <span key={key}>
            {key.replaceAll("_", " ")}: <strong>{value}</strong>
          </span>
        ))}
      </div>
      {Object.keys(timings).length ? (
        <div className="timing-list">
          {Object.entries(timings).map(([key, value]) => (
            <span key={key}>
              {key}: <strong>{value}ms</strong>
            </span>
          ))}
        </div>
      ) : null}
      {incident.cache_hit ? <p className="cache-note">Returned from cache</p> : null}
    </article>
  );
}
