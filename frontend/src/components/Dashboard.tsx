import { useState, useEffect } from 'react';
import { Download, ArrowLeft, Loader, TrendingUp } from 'lucide-react';
import { useAppContext } from '../context/AppContext';
import { getHierarchicalData, runMLAnalysis, getChartData, exportExcel, exportCSV } from '../services/api';
import HierarchicalNav from './HierarchicalNav';
import Charts from './Charts';
import MapVisualization from './MapVisualization';
import MLInsightsPanel from './MLInsightsPanel';
import './Dashboard.css';

interface DashboardProps {
  onBackToUpload: () => void;
}

const Dashboard = ({ onBackToUpload }: DashboardProps) => {
  const {
    hierarchicalData,
    setHierarchicalData,
    mlInsights,
    setMlInsights,
    chartData,
    setChartData,
    filters,
    loading,
    setLoading,
    error,
    setError,
  } = useAppContext();

  const [analysisRunning, setAnalysisRunning] = useState(false);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    setLoading(true);
    setError(null);

    try {
      console.log('Loading dashboard data...');
      
      // Load hierarchical data
      const hierData = await getHierarchicalData();
      console.log('Hierarchical data loaded:', hierData);
      setHierarchicalData(hierData);

      // Load initial chart data
      const charts = await getChartData({});
      console.log('Chart data loaded:', charts);
      setChartData(charts.charts);
    } catch (err: any) {
      console.error('Error loading dashboard data:', err);
      setError(err.response?.data?.error || 'Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  const runAnalysis = async () => {
    setAnalysisRunning(true);
    setError(null);

    try {
      const result = await runMLAnalysis();
      setMlInsights(result.insights);
    } catch (err: any) {
      setError(err.response?.data?.error || 'Failed to run ML analysis');
    } finally {
      setAnalysisRunning(false);
    }
  };

  const handleExport = async (format: 'excel' | 'csv') => {
    setError(null);

    try {
      const blob = format === 'excel' ? await exportExcel(filters) : await exportCSV(filters);
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `aadhaar_data.${format === 'excel' ? 'xlsx' : 'csv'}`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch (err: any) {
      setError(err.response?.data?.error || `Failed to export ${format.toUpperCase()}`);
    }
  };

  useEffect(() => {
    // Reload chart data when filters change
    const loadChartData = async () => {
      try {
        const charts = await getChartData(filters);
        setChartData(charts.charts);
      } catch (err) {
        console.error('Failed to load chart data:', err);
      }
    };

    if (hierarchicalData) {
      loadChartData();
    }
  }, [filters]);

  if (loading) {
    return (
      <div className="loading-container">
        <div className="loading-spinner"></div>
        <p>Loading dashboard...</p>
      </div>
    );
  }

  return (
    <div className="dashboard">
      <div className="container">
        {/* Dashboard Header */}
        <div className="dashboard-header">
          <div>
            <h1>Data Analytics Dashboard</h1>
            <p>Explore and analyze consolidated Aadhaar datasets</p>
          </div>
          <div className="header-actions">
            <button className="btn btn-secondary" onClick={onBackToUpload}>
              <ArrowLeft size={18} />
              Back to Upload
            </button>
          </div>
        </div>

        {error && (
          <div className="alert alert-error">
            {error}
          </div>
        )}

        {/* Stats Cards */}
        {hierarchicalData && (
          <div className="stats-grid grid grid-cols-4">
            <div className="stat-card">
              <h3>Total Records</h3>
              <p className="stat-value">{hierarchicalData.metadata.total_records.toLocaleString()}</p>
            </div>
            <div className="stat-card">
              <h3>States</h3>
              <p className="stat-value">{hierarchicalData.metadata.unique_states.length}</p>
            </div>
            <div className="stat-card">
              <h3>Districts</h3>
              <p className="stat-value">{hierarchicalData.metadata.unique_districts.length}</p>
            </div>
            <div className="stat-card">
              <h3>Pin Codes</h3>
              <p className="stat-value">{hierarchicalData.metadata.unique_pin_codes.length}</p>
            </div>
          </div>
        )}

        {/* Action Buttons */}
        <div className="action-bar">
          <button
            className="btn btn-primary"
            onClick={runAnalysis}
            disabled={analysisRunning || !hierarchicalData}
          >
            {analysisRunning ? (
              <>
                <Loader className="icon-spin" size={18} />
                Running AI Analysis...
              </>
            ) : (
              <>
                <TrendingUp size={18} />
                Run ML Analysis
              </>
            )}
          </button>

          <div className="export-buttons">
            <button className="btn btn-secondary" onClick={() => handleExport('excel')}>
              <Download size={18} />
              Export Excel
            </button>
            <button className="btn btn-secondary" onClick={() => handleExport('csv')}>
              <Download size={18} />
              Export CSV
            </button>
          </div>
        </div>

        {/* ML Insights */}
        {mlInsights && <MLInsightsPanel insights={mlInsights} />}

        {/* Hierarchical Navigation */}
        {hierarchicalData && <HierarchicalNav data={hierarchicalData} />}

        {/* Visualizations */}
        <div className="viz-section">
          <h2 className="section-title">Data Visualizations</h2>
          <div className="grid grid-cols-2">
            <div className="card">
              <Charts chartData={chartData} />
            </div>
            <div className="card">
              <MapVisualization filters={filters} />
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
