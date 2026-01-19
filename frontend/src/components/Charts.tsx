import { Chart as ChartJS, ArcElement, CategoryScale, LinearScale, BarElement, LineElement, PointElement, Title, Tooltip, Legend } from 'chart.js';
import { Bar, Pie, Line } from 'react-chartjs-2';
import { ChartData } from '../services/api';
import './Charts.css';

ChartJS.register(
  ArcElement,
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  Title,
  Tooltip,
  Legend
);

interface ChartsProps {
  chartData: ChartData | null;
}

const Charts = ({ chartData }: ChartsProps) => {
  if (!chartData) {
    return (
      <div className="charts-loading">
        <p>Loading chart data...</p>
      </div>
    );
  }

  const ageGroupData = {
    labels: chartData.age_group_distribution.labels,
    datasets: [
      {
        label: 'Age Group Distribution',
        data: chartData.age_group_distribution.values,
        backgroundColor: [
          'rgba(255, 99, 132, 0.8)',
          'rgba(54, 162, 235, 0.8)',
          'rgba(255, 206, 86, 0.8)',
          'rgba(75, 192, 192, 0.8)',
          'rgba(153, 102, 255, 0.8)',
        ],
        borderColor: [
          'rgba(255, 99, 132, 1)',
          'rgba(54, 162, 235, 1)',
          'rgba(255, 206, 86, 1)',
          'rgba(75, 192, 192, 1)',
          'rgba(153, 102, 255, 1)',
        ],
        borderWidth: 2,
      },
    ],
  };

  const datasetSourceData = {
    labels: chartData.dataset_source_distribution?.labels || ['Biometric Data', 'Enrollment Data', 'Demographic Data'],
    datasets: [
      {
        label: 'Records by Dataset Source',
        data: chartData.dataset_source_distribution?.values || [0, 0, 0],
        backgroundColor: [
          'rgba(59, 130, 246, 0.8)',   // Blue for Biometric
          'rgba(16, 185, 129, 0.8)',   // Green for Enrollment
          'rgba(245, 158, 11, 0.8)',   // Orange for Demographic
        ],
        borderColor: [
          'rgba(59, 130, 246, 1)',
          'rgba(16, 185, 129, 1)',
          'rgba(245, 158, 11, 1)',
        ],
        borderWidth: 2,
      },
    ],
  };

  const stateData = {
    labels: chartData.state_distribution.labels,
    datasets: [
      {
        label: 'Records by State',
        data: chartData.state_distribution.values,
        backgroundColor: 'rgba(37, 99, 235, 0.8)',
        borderColor: 'rgba(37, 99, 235, 1)',
        borderWidth: 2,
      },
    ],
  };

  const districtData = {
    labels: chartData.district_distribution.labels,
    datasets: [
      {
        label: 'Records by District',
        data: chartData.district_distribution.values,
        backgroundColor: 'rgba(16, 185, 129, 0.8)',
        borderColor: 'rgba(16, 185, 129, 1)',
        borderWidth: 2,
      },
    ],
  };

  const timeSeriesData = {
    labels: chartData.time_series.labels,
    datasets: [
      {
        label: 'Records Over Time',
        data: chartData.time_series.values,
        fill: false,
        borderColor: 'rgba(139, 92, 246, 1)',
        backgroundColor: 'rgba(139, 92, 246, 0.8)',
        tension: 0.1,
        borderWidth: 2,
      },
    ],
  };

  const pieOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'bottom' as const,
        labels: {
          padding: 15,
          font: {
            size: 12
          }
        }
      },
      title: {
        display: false,
      },
      tooltip: {
        callbacks: {
          label: function(context: any) {
            const label = context.label || '';
            const value = context.parsed || 0;
            const total = context.dataset.data.reduce((a: number, b: number) => a + b, 0);
            const percentage = ((value / total) * 100).toFixed(1);
            return `${label}: ${value.toLocaleString()} (${percentage}%)`;
          }
        }
      }
    },
  };

  const barOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        display: false,
      },
      title: {
        display: false,
      },
      tooltip: {
        callbacks: {
          label: function(context: any) {
            return `Records: ${context.parsed.y.toLocaleString()}`;
          }
        }
      }
    },
    scales: {
      y: {
        beginAtZero: true,
        ticks: {
          callback: function(value: any) {
            return value.toLocaleString();
          }
        }
      }
    }
  };

  const lineOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        display: false,
      },
      title: {
        display: false,
      },
      tooltip: {
        callbacks: {
          label: function(context: any) {
            return `Records: ${context.parsed.y.toLocaleString()}`;
          }
        }
      }
    },
    scales: {
      y: {
        beginAtZero: true,
        ticks: {
          callback: function(value: any) {
            return value.toLocaleString();
          }
        }
      }
    }
  };

  return (
    <div className="charts-container">
      <h3 className="charts-title">Data Analytics</h3>
      
      <div className="chart-grid">
        <div className="chart-wrapper">
          <h4>Age Group Distribution</h4>
          <div className="chart-canvas">
            <Pie data={ageGroupData} options={pieOptions} />
          </div>
        </div>

        <div className="chart-wrapper">
          <h4>Dataset Source Distribution</h4>
          <div className="chart-canvas">
            <Pie data={datasetSourceData} options={pieOptions} />
          </div>
        </div>

        <div className="chart-wrapper">
          <h4>Top States by Records</h4>
          <div className="chart-canvas">
            <Bar data={stateData} options={barOptions} />
          </div>
        </div>

        <div className="chart-wrapper">
          <h4>Top Districts by Records</h4>
          <div className="chart-canvas">
            <Bar data={districtData} options={barOptions} />
          </div>
        </div>

        <div className="chart-wrapper">
          <h4>Time Series Analysis</h4>
          <div className="chart-canvas">
            <Line data={timeSeriesData} options={lineOptions} />
          </div>
        </div>
      </div>
    </div>
  );
};

export default Charts;
