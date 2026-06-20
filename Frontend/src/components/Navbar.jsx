import { Activity, BarChart3, FileText, Map } from "lucide-react";
import { NavLink } from "react-router-dom";

const links = [
  { to: "/", label: "Dashboard", icon: Activity },
  { to: "/report", label: "Report", icon: FileText },
  { to: "/analytics", label: "Analytics", icon: BarChart3 },
  { to: "/map", label: "Map", icon: Map },
];

export default function Navbar() {
  return (
    <nav className="navbar">
      <div className="brand">
        <span className="brand-mark">AI</span>
        <span>Disaster Response</span>
      </div>
      <div className="nav-links">
        {links.map(({ to, label, icon: Icon }) => (
          <NavLink key={to} to={to} className="nav-link">
            <Icon size={18} />
            <span>{label}</span>
          </NavLink>
        ))}
      </div>
    </nav>
  );
}

