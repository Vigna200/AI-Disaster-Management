import { useEffect, useState } from "react";

import MapComponent from "../components/MapComponent";
import { getReports } from "../services/api";

export default function MapView() {
  const [reports, setReports] = useState([]);

  useEffect(() => {
    getReports().then(({ data }) => setReports(data)).catch(() => setReports([]));
  }, []);

  return (
    <div className="page-grid">
      <div className="section-head">
        <h1>Map View</h1>
        <p>Disaster markers and response resource locations on Leaflet maps.</p>
      </div>
      <MapComponent incidents={reports} />
    </div>
  );
}

