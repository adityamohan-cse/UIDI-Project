import { useEffect, useState } from 'react';
import { MapContainer, TileLayer, CircleMarker, Popup } from 'react-leaflet';
import { getMapData } from '../services/api';
import 'leaflet/dist/leaflet.css';
import './MapVisualization.css';

interface MapVisualizationProps {
  filters: any;
}

interface MapDataPoint {
  state: string;
  district: string;
  count: number;
  biometric: number;
  enrollment: number;
  demographic: number;
  coordinates: {
    lat: number;
    lng: number;
  };
}

const MapVisualization = ({ filters }: MapVisualizationProps) => {
  const [mapData, setMapData] = useState<MapDataPoint[]>([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    loadMapData();
  }, [filters]);

  const loadMapData = async () => {
    setLoading(true);
    try {
      const result = await getMapData(filters);
      setMapData(result.map_data || []);
    } catch (err) {
      console.error('Failed to load map data:', err);
      setMapData([]);
    } finally {
      setLoading(false);
    }
  };

  const getMarkerSize = (count: number) => {
    const maxCount = Math.max(...mapData.map(d => d.count), 1);
    return 5 + (count / maxCount) * 15; // Size between 5 and 20
  };

  const getMarkerColor = (count: number) => {
    const maxCount = Math.max(...mapData.map(d => d.count), 1);
    const intensity = count / maxCount;
    
    if (intensity > 0.7) return '#ef4444'; // Red for high
    if (intensity > 0.4) return '#f59e0b'; // Orange for medium
    return '#10b981'; // Green for low
  };

  if (loading) {
    return (
      <div className="map-loading">
        <div className="loading-spinner"></div>
        <p>Loading map...</p>
      </div>
    );
  }

  return (
    <div className="map-visualization">
      <h3 className="map-title">Geographic Distribution</h3>
      <div className="map-container">
        <MapContainer
          center={[20.5937, 78.9629]} // Center of India
          zoom={5}
          style={{ height: '100%', width: '100%' }}
        >
          <TileLayer
            attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
            url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          />
          
          {mapData.map((point, index) => (
            <CircleMarker
              key={index}
              center={[point.coordinates.lat, point.coordinates.lng]}
              radius={getMarkerSize(point.count)}
              fillColor={getMarkerColor(point.count)}
              fillOpacity={0.7}
              color="#fff"
              weight={2}
            >
              <Popup>
                <div className="map-popup">
                  <h4>{point.district}</h4>
                  <p><strong>State:</strong> {point.state}</p>
                  {filters.date && <p><strong>Date:</strong> {filters.date}</p>}
                  {filters.month && !filters.date && <p><strong>Month:</strong> {filters.month}</p>}
                  <p><strong>Total Records:</strong> {point.count.toLocaleString()}</p>
                  <hr style={{ margin: '8px 0', borderColor: '#e5e7eb' }} />
                  <p><strong>Dataset Breakdown:</strong></p>
                  <p style={{ marginLeft: '10px' }}>🔵 Biometric: {point.biometric.toLocaleString()}</p>
                  <p style={{ marginLeft: '10px' }}>🟢 Enrollment: {point.enrollment.toLocaleString()}</p>
                  <p style={{ marginLeft: '10px' }}>🟠 Demographic: {point.demographic.toLocaleString()}</p>
                </div>
              </Popup>
            </CircleMarker>
          ))}
        </MapContainer>
      </div>
      
      <div className="map-legend">
        <h4>Legend</h4>
        <div className="legend-item">
          <div className="legend-marker" style={{ backgroundColor: '#10b981' }}></div>
          <span>Low Density</span>
        </div>
        <div className="legend-item">
          <div className="legend-marker" style={{ backgroundColor: '#f59e0b' }}></div>
          <span>Medium Density</span>
        </div>
        <div className="legend-item">
          <div className="legend-marker" style={{ backgroundColor: '#ef4444' }}></div>
          <span>High Density</span>
        </div>
      </div>
    </div>
  );
};

export default MapVisualization;
