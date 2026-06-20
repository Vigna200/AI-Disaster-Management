import { useEffect, useMemo, useState } from "react";

import ChartBox from "../components/ChartBox";
import { getReports } from "../services/api";

function groupBy(reports, key) {
  const counts = reports.reduce((acc, report) => {
    const value = report[key] || "unknown";
    acc[value] = (acc[value] || 0) + 1;
    return acc;
  }, {});
  return Object.entries(counts).map(([name, count]) => ({ name, count }));
}

export default function Analytics() {
  const [reports, setReports] = useState([]);

  useEffect(() => {
    getReports().then(({ data }) => setReports(data)).catch(() => setReports([]));
  }, []);

  const disasterFrequency = useMemo(() => groupBy(reports, "disaster_type"), [reports]);
  const severityDistribution = useMemo(() => groupBy(reports, "severity"), [reports]);

  return (
    <div className="page-grid">
      <div className="section-head">
        <h1>Analytics</h1>
        <p>Disaster frequency and severity distribution from stored reports.</p>
      </div>
      <div className="analytics-grid">
        <ChartBox title="Disaster Frequency" data={disasterFrequency} />
        <ChartBox title="Severity Distribution" data={severityDistribution} type="pie" />
      </div>
    </div>
  );
}

