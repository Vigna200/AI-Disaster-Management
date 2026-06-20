import { LocateFixed, Send } from "lucide-react";
import { useState } from "react";

import { analyzeReport } from "../services/api";

export default function ReportForm({ onResult }) {
  const [report, setReport] = useState("Flood in Chennai affecting 300 people");
  const [location, setLocation] = useState("Chennai");
  const [latitude, setLatitude] = useState("13.0827");
  const [longitude, setLongitude] = useState("80.2707");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  function useCurrentLocation() {
    if (!navigator.geolocation) {
      setError("Geolocation is not available in this browser");
      return;
    }

    navigator.geolocation.getCurrentPosition(
      (position) => {
        setLatitude(position.coords.latitude.toFixed(6));
        setLongitude(position.coords.longitude.toFixed(6));
      },
      () => setError("Unable to read current location")
    );
  }

  async function handleSubmit(event) {
    event.preventDefault();
    if (!Number.isFinite(Number(latitude)) || !Number.isFinite(Number(longitude))) {
      setError("Latitude and longitude must be valid numbers");
      return;
    }

    setLoading(true);
    setError("");

    try {
      const { data } = await analyzeReport({
        report,
        location,
        latitude: latitude ? Number(latitude) : null,
        longitude: longitude ? Number(longitude) : null,
      });
      onResult(data);
    } catch (requestError) {
      const detail = requestError.response?.data?.detail;
      setError(Array.isArray(detail) ? detail.map((item) => item.msg).join(", ") : detail || "Unable to analyze report");
    } finally {
      setLoading(false);
    }
  }

  return (
    <form className="form-panel" onSubmit={handleSubmit}>
      <label>
        Disaster report
        <textarea
          value={report}
          onChange={(event) => setReport(event.target.value)}
          rows={5}
          placeholder="Flood in Chennai, 300 people affected..."
        />
      </label>
      <label>
        Location
        <input
          value={location}
          onChange={(event) => setLocation(event.target.value)}
          placeholder="City or district"
        />
      </label>
      <div className="coordinate-row">
        <label>
          Latitude
          <input
            value={latitude}
            onChange={(event) => setLatitude(event.target.value)}
            placeholder="13.0827"
          />
        </label>
        <label>
          Longitude
          <input
            value={longitude}
            onChange={(event) => setLongitude(event.target.value)}
            placeholder="80.2707"
          />
        </label>
      </div>
      <button className="secondary-button" type="button" onClick={useCurrentLocation}>
        <LocateFixed size={18} />
        Use Current Location
      </button>
      {error ? <p className="error-text">{error}</p> : null}
      <button type="submit" disabled={loading}>
        <Send size={18} />
        {loading ? "Analyzing" : "Analyze Report"}
      </button>
      {loading ? <p className="helper-text">Running planner, assessment, fraud, RAG, resource, and critic agents...</p> : null}
    </form>
  );
}
