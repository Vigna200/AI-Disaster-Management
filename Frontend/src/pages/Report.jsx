import { useState } from "react";

import IncidentCard from "../components/IncidentCard";
import ReportForm from "../components/ReportForm";

export default function Report() {
  const [result, setResult] = useState(null);

  return (
    <div className="split-layout">
      <section>
        <div className="section-head">
          <h1>Submit Disaster Report</h1>
          <p>FastAPI sends this report through LangGraph agents for severity, fraud, RAG, and resource planning.</p>
        </div>
        <ReportForm onResult={setResult} />
      </section>
      <section>
        <div className="section-head compact">
          <h2>AI Response</h2>
        </div>
        {result ? <IncidentCard incident={result} /> : <p className="empty-state">Analysis appears here.</p>}
      </section>
    </div>
  );
}

