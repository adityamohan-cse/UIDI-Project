import { Database } from 'lucide-react';
import './Header.css';

const Header = () => {
  return (
    <header className="header">
      <div className="container">
        <div className="header-content">
          <div className="logo">
            <Database size={32} />
            <span>Aadhaar Analytics</span>
          </div>
          <nav className="nav">
            <span className="nav-item">Dashboard</span>
          </nav>
        </div>
      </div>
    </header>
  );
};

export default Header;
