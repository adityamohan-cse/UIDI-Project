import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

export interface UploadResponse {
  success: boolean;
  dataset_type: string;
  filename: string;
  rows: number;
  columns: string[];
  message: string;
}

export interface DatasetStatus {
  uploaded: boolean;
  filename?: string;
  rows?: number;
  columns?: string[];
  uploaded_at?: string;
}

export interface DatasetsStatus {
  biometric: DatasetStatus;
  enrollment: DatasetStatus;
  demographic: DatasetStatus;
  can_consolidate: boolean;
  is_consolidated: boolean;
}

export interface ConsolidateResponse {
  success: boolean;
  message: string;
  total_rows: number;
  unique_dates: number;
  unique_states: number;
  unique_districts: number;
}

export interface MLInsights {
  district_clustering: any;
  anomaly_detection: any;
  age_group_patterns: any;
  state_trends: any;
  recommendations: string[];
}

export interface HierarchicalData {
  hierarchy: any;
  metadata: {
    unique_dates: string[];
    unique_months?: string[];
    unique_states: string[];
    unique_districts: string[];
    unique_pin_codes: string[];
    age_groups: string[];
    total_records: number;
  };
  summary: any;
}

export interface ChartData {
  age_group_distribution: {
    labels: string[];
    values: number[];
  };
  dataset_source_distribution: {
    labels: string[];
    values: number[];
  };
  state_distribution: {
    labels: string[];
    values: number[];
  };
  district_distribution: {
    labels: string[];
    values: number[];
  };
  time_series: {
    labels: string[];
    values: number[];
  };
}

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 120000, // 2 minutes for large datasets
});

export const uploadDataset = async (file: File, datasetType: string): Promise<UploadResponse> => {
  const formData = new FormData();
  formData.append('file', file);
  
  const response = await api.post<UploadResponse>(`/upload/${datasetType}`, formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  
  return response.data;
};

export const getDatasetsStatus = async (): Promise<DatasetsStatus> => {
  const response = await api.get<DatasetsStatus>('/datasets/status');
  return response.data;
};

export const consolidateDatasets = async (): Promise<ConsolidateResponse> => {
  const response = await api.post<ConsolidateResponse>('/consolidate', {}, {
    timeout: 600000, // 10 minutes for consolidation of large datasets
  });
  return response.data;
};

export const runMLAnalysis = async (): Promise<{ success: boolean; insights: MLInsights }> => {
  const response = await api.post('/analyze');
  return response.data;
};

export const getHierarchicalData = async (): Promise<HierarchicalData> => {
  const response = await api.get<HierarchicalData>('/data/hierarchy');
  return response.data;
};

export const filterData = async (filters: any): Promise<any> => {
  const response = await api.post('/data/filter', filters);
  return response.data;
};

export const getChartData = async (filters: any): Promise<{ success: boolean; charts: ChartData }> => {
  const response = await api.post('/visualization/charts', filters);
  return response.data;
};

export const getMapData = async (filters: any): Promise<any> => {
  const response = await api.post('/visualization/map', filters);
  return response.data;
};

export const exportExcel = async (filters: any = {}): Promise<Blob> => {
  const response = await api.post('/export/excel', filters, {
    responseType: 'blob',
  });
  return response.data;
};

export const exportCSV = async (filters: any = {}): Promise<Blob> => {
  const response = await api.post('/export/csv', filters, {
    responseType: 'blob',
  });
  return response.data;
};

export default api;
