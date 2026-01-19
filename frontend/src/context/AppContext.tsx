import React, { createContext, useContext, useState, ReactNode } from 'react';
import { DatasetsStatus, HierarchicalData, MLInsights, ChartData } from '../services/api';

interface AppContextType {
  datasetsStatus: DatasetsStatus | null;
  setDatasetsStatus: (status: DatasetsStatus | null) => void;
  hierarchicalData: HierarchicalData | null;
  setHierarchicalData: (data: HierarchicalData | null) => void;
  mlInsights: MLInsights | null;
  setMlInsights: (insights: MLInsights | null) => void;
  chartData: ChartData | null;
  setChartData: (data: ChartData | null) => void;
  filters: FilterState;
  setFilters: (filters: FilterState) => void;
  loading: boolean;
  setLoading: (loading: boolean) => void;
  error: string | null;
  setError: (error: string | null) => void;
}

interface FilterState {
  date: string;
  month: string;
  state: string;
  district: string;
  pin_code: string;
  age_group: string;
}

const defaultFilters: FilterState = {
  date: '',
  month: '',
  state: '',
  district: '',
  pin_code: '',
  age_group: '',
};

const AppContext = createContext<AppContextType | undefined>(undefined);

export const AppProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [datasetsStatus, setDatasetsStatus] = useState<DatasetsStatus | null>(null);
  const [hierarchicalData, setHierarchicalData] = useState<HierarchicalData | null>(null);
  const [mlInsights, setMlInsights] = useState<MLInsights | null>(null);
  const [chartData, setChartData] = useState<ChartData | null>(null);
  const [filters, setFilters] = useState<FilterState>(defaultFilters);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  return (
    <AppContext.Provider
      value={{
        datasetsStatus,
        setDatasetsStatus,
        hierarchicalData,
        setHierarchicalData,
        mlInsights,
        setMlInsights,
        chartData,
        setChartData,
        filters,
        setFilters,
        loading,
        setLoading,
        error,
        setError,
      }}
    >
      {children}
    </AppContext.Provider>
  );
};

export const useAppContext = (): AppContextType => {
  const context = useContext(AppContext);
  if (!context) {
    throw new Error('useAppContext must be used within an AppProvider');
  }
  return context;
};
