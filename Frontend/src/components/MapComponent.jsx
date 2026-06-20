import L from "leaflet";
import { MapContainer, Marker, Popup, TileLayer } from "react-leaflet";

const defaultCenter = [13.0827, 80.2707];

const markerIcon = new L.Icon({
  iconUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon.png",
  iconRetinaUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon-2x.png",
  shadowUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-shadow.png",
  iconSize: [25, 41],
  iconAnchor: [12, 41],
});

const sampleShelters = [
  { name: "North Relief Shelter", position: [13.101, 80.252] },
  { name: "Medical Staging Area", position: [13.061, 80.279] },
];

export default function MapComponent({ incidents = [] }) {
  const mappedIncidents = incidents.filter((incident) => incident.latitude && incident.longitude);

  return (
    <div className="map-wrap">
      <MapContainer center={defaultCenter} zoom={11} scrollWheelZoom className="leaflet-map">
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />
        {mappedIncidents.map((incident) => (
          <Marker
            key={incident.id}
            icon={markerIcon}
            position={[incident.latitude, incident.longitude]}
          >
            <Popup>
              <strong>{incident.disaster_type}</strong>
              <br />
              {incident.location}
              <br />
              Severity: {incident.severity}
            </Popup>
          </Marker>
        ))}
        {sampleShelters.map((shelter) => (
          <Marker key={shelter.name} icon={markerIcon} position={shelter.position}>
            <Popup>{shelter.name}</Popup>
          </Marker>
        ))}
      </MapContainer>
    </div>
  );
}

