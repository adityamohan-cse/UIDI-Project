import { Sparkles, TrendingUp, AlertTriangle, Users } from 'lucide-react';
import { MLInsights } from '../services/api';
import './MLInsightsPanel.css';

interface MLInsightsPanelProps {
  insights: MLInsights;
}

const MLInsightsPanel = ({ insights }: MLInsightsPanelProps) => {
  return (
    <div className="ml-insights-panel card">
      <div className="panel-header">
        <div className="header-title">
          <Sparkles size={24} />
          <h2>AI & Machine Learning Insights</h2>
        </div>
      </div>

      <div className="insights-grid grid grid-cols-2">
        {/* District Clustering */}
        <div className="insight-card">
          <div className="insight-header">
            <TrendingUp size={20} />
            <h3>District Clustering Analysis</h3>
          </div>
          {insights.district_clustering.clusters && insights.district_clustering.clusters.length > 0 ? (
            <div className="cluster-results">
              <p className="insight-summary">{insights.district_clustering.message}</p>
              <div className="clusters-list">
                {insights.district_clustering.clusters.map((cluster: any) => (
                  <div key={cluster.cluster_id} className="cluster-item">
                    <div className="cluster-header">
                      <span className="cluster-badge">Cluster {cluster.cluster_id + 1}</span>
                      <span className="cluster-count">{cluster.num_districts} districts</span>
                    </div>
                    <p className="cluster-char">{cluster.characteristics}</p>
                    <div className="cluster-stats">
                      <span>Avg Pin Codes: {cluster.avg_pin_codes.toFixed(1)}</span>
                      <span>Avg Records: {cluster.avg_records.toFixed(0)}</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          ) : (
            <p className="no-data">{insights.district_clustering.message}</p>
          )}
        </div>

        {/* Anomaly Detection */}
        <div className="insight-card">
          <div className="insight-header">
            <AlertTriangle size={20} />
            <h3>Anomaly Detection</h3>
          </div>
          {insights.anomaly_detection.total_anomalies > 0 ? (
            <div className="anomaly-results">
              <div className="anomaly-summary">
                <div className="anomaly-stat">
                  <span className="stat-label">Total Anomalies</span>
                  <span className="stat-value danger">{insights.anomaly_detection.total_anomalies}</span>
                </div>
                <div className="anomaly-stat">
                  <span className="stat-label">Percentage</span>
                  <span className="stat-value warning">
                    {insights.anomaly_detection.anomaly_percentage.toFixed(2)}%
                  </span>
                </div>
              </div>
              
              {insights.anomaly_detection.top_anomalous_districts && (
                <div className="top-anomalies">
                  <h4>Top Anomalous Districts</h4>
                  <ul>
                    {insights.anomaly_detection.top_anomalous_districts.map((item: any, idx: number) => (
                      <li key={idx}>
                        <span>{item.district}</span>
                        <span className="badge badge-warning">{item.anomaly_count} anomalies</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          ) : (
            <p className="no-data">No anomalies detected</p>
          )}
        </div>

        {/* Age Group Patterns */}
        <div className="insight-card">
          <div className="insight-header">
            <Users size={20} />
            <h3>Age Group Patterns</h3>
          </div>
          {insights.age_group_patterns.dominant_age_groups && (
            <div className="age-patterns">
              <h4>Dominant Age Groups</h4>
              <div className="age-list">
                {insights.age_group_patterns.dominant_age_groups.map((item: any, idx: number) => (
                  <div key={idx} className="age-item">
                    <div className="age-info">
                      <span className="age-label">{item.age_group}</span>
                      <span className="age-count">{item.count.toLocaleString()} records</span>
                    </div>
                    <div className="age-bar">
                      <div
                        className="age-bar-fill"
                        style={{ width: `${item.percentage}%` }}
                      ></div>
                    </div>
                    <span className="age-percentage">{item.percentage.toFixed(1)}%</span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>

        {/* State Trends */}
        <div className="insight-card">
          <div className="insight-header">
            <TrendingUp size={20} />
            <h3>State-wise Trends</h3>
          </div>
          {insights.state_trends.state_statistics && (
            <div className="state-trends">
              <p className="trend-summary">
                Analyzing {insights.state_trends.total_states} states
              </p>
              <div className="states-list">
                {insights.state_trends.state_statistics.slice(0, 5).map((state: any, idx: number) => (
                  <div key={idx} className="state-item">
                    <div className="state-name">{state.state}</div>
                    <div className="state-stats">
                      <span>{state.total_records.toLocaleString()} records</span>
                      <span>{state.unique_districts} districts</span>
                      <span>{state.unique_pin_codes} pin codes</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Recommendations */}
      {insights.recommendations && insights.recommendations.length > 0 && (
        <div className="recommendations">
          <h3>AI Recommendations</h3>
          <ul className="recommendations-list">
            {insights.recommendations.map((rec: string, idx: number) => (
              <li key={idx}>{rec}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default MLInsightsPanel;
