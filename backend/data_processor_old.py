"""
Data Processing Module
Handles loading, merging, consolidation, and classification of Aadhaar datasets
"""

import pandas as pd
import numpy as np
from datetime import datetime
from typing import Dict, List, Any


class DataProcessor:
    """Processes and consolidates Aadhaar datasets"""
    
    def __init__(self):
        self.common_columns = ['date', 'state', 'district', 'pin_code', 'age_group']
    
    def load_file(self, filepath: str) -> pd.DataFrame:
        """Load CSV or Excel file into pandas DataFrame"""
        try:
            if filepath.endswith('.csv'):
                df = pd.read_csv(filepath)
            elif filepath.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(filepath)
            else:
                raise ValueError("Unsupported file format")
            
            # Standardize column names
            df.columns = df.columns.str.lower().str.strip().str.replace(' ', '_')
            
            # Parse date column
            if 'date' in df.columns:
                df['date'] = pd.to_datetime(df['date'], errors='coerce')
            
            return df
        
        except Exception as e:
            raise Exception(f"Error loading file: {str(e)}")
    
    def consolidate_datasets(self, biometric_df: pd.DataFrame, 
                           enrollment_df: pd.DataFrame, 
                           demographic_df: pd.DataFrame) -> pd.DataFrame:
        """
        Consolidate three datasets into one unified dataset
        Merges on common columns: date, state, district, pin_code, age_group
        """
        try:
            # Create copies
            biometric_df = biometric_df.copy()
            enrollment_df = enrollment_df.copy()
            demographic_df = demographic_df.copy()
            
            # Standardize date format
            for df in [biometric_df, enrollment_df, demographic_df]:
                if 'date' in df.columns:
                    df['date'] = pd.to_datetime(df['date'], errors='coerce')
            
            # Convert pin_code to string for consistent merging
            for df in [biometric_df, enrollment_df, demographic_df]:
                if 'pin_code' in df.columns:
                    df['pin_code'] = df['pin_code'].astype(str)
            
            # Merge on all common keys for better data integration
            merge_keys = ['date', 'state', 'district', 'pin_code', 'age_group']
            
            # First merge: biometric + enrollment
            merged_df = pd.merge(
                biometric_df, 
                enrollment_df, 
                on=merge_keys, 
                how='outer',
                suffixes=('_bio', '_enr')
            )
            
            # Second merge: add demographic
            consolidated_df = pd.merge(
                merged_df,
                demographic_df,
                on=merge_keys,
                how='outer',
                suffixes=('', '_demo')
            )
            
            # Fill missing values appropriately
            consolidated_df['pin_code'] = consolidated_df['pin_code'].fillna('Unknown')
            consolidated_df['age_group'] = consolidated_df['age_group'].fillna('Unknown')
            consolidated_df['state'] = consolidated_df['state'].fillna('Unknown')
            consolidated_df['district'] = consolidated_df['district'].fillna('Unknown')
            
            # Fill numeric columns with 0
            for col in consolidated_df.select_dtypes(include=['float64', 'int64']).columns:
                consolidated_df[col] = consolidated_df[col].fillna(0)
            
            # Fill string columns with empty string
            for col in consolidated_df.select_dtypes(include=['object']).columns:
                if col not in ['date', 'state', 'district', 'pin_code', 'age_group']:
                    consolidated_df[col] = consolidated_df[col].fillna('')
            
            # Add derived columns
            consolidated_df['year'] = consolidated_df['date'].dt.year
            consolidated_df['month'] = consolidated_df['date'].dt.month
            consolidated_df['quarter'] = consolidated_df['date'].dt.quarter
            consolidated_df['date_str'] = consolidated_df['date'].dt.strftime('%Y-%m-%d')
            
            return consolidated_df
        
        except Exception as e:
            raise Exception(f"Error consolidating datasets: {str(e)}")
    
    def classify_data(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Classify and organize data hierarchically
        Returns nested structure: dates -> states -> districts -> pin_codes
        """
        try:
            # Ensure pin_code is string
            df['pin_code'] = df['pin_code'].astype(str)
            
            # Get unique values
            unique_dates = sorted([d for d in df['date'].dt.strftime('%Y-%m-%d').unique() if pd.notna(d)])
            unique_states = sorted([s for s in df['state'].unique() if pd.notna(s) and s != ''])
            unique_districts = sorted([d for d in df['district'].unique() if pd.notna(d) and d != ''])
            unique_pin_codes = sorted([p for p in df['pin_code'].unique() if pd.notna(p) and p != '' and p != 'Unknown'])
            age_groups = sorted([a for a in df['age_group'].unique() if pd.notna(a) and a != ''])
            
            classified = {
                'hierarchy': {},
                'metadata': {
                    'unique_dates': unique_dates,
                    'unique_states': unique_states,
                    'unique_districts': unique_districts,
                    'unique_pin_codes': unique_pin_codes,
                    'age_groups': age_groups,
                    'total_records': int(len(df))
                },
                'summary': {}
            }
            
            # Build hierarchical structure
            for date in unique_dates:
                date_data = df[df['date'].dt.strftime('%Y-%m-%d') == date]
                classified['hierarchy'][date] = {}
                
                for state in date_data['state'].unique():
                    if pd.isna(state) or state == '':
                        continue
                    state_data = date_data[date_data['state'] == state]
                    classified['hierarchy'][date][state] = {}
                    
                    for district in state_data['district'].unique():
                        if pd.isna(district) or district == '':
                            continue
                        district_data = state_data[state_data['district'] == district]
                        
                        # Get pin codes for this district
                        pin_codes = [str(p) for p in district_data['pin_code'].unique() 
                                   if pd.notna(p) and str(p) != '' and str(p) != 'Unknown']
                        
                        # Age group distribution
                        age_dist = district_data['age_group'].value_counts().to_dict()
                        
                        classified['hierarchy'][date][state][district] = {
                            'pin_codes': sorted(pin_codes),
                            'total_records': int(len(district_data)),
                            'age_group_distribution': {str(k): int(v) for k, v in age_dist.items()}
                        }
            
            # Create summary statistics by state
            state_summary = df.groupby('state').agg({
                'district': 'nunique',
                'pin_code': 'nunique'
            }).to_dict()
            classified['summary']['by_state'] = {k: {kk: int(vv) for kk, vv in v.items()} 
                                                 for k, v in state_summary.items()}
            
            # Summary by district - convert to serializable format
            district_summary = df.groupby(['state', 'district']).size().to_dict()
            classified['summary']['by_district'] = {f"{k[0]}-{k[1]}": int(v) 
                                                    for k, v in district_summary.items()}
            
            # Summary by age group
            age_summary = df['age_group'].value_counts().to_dict()
            classified['summary']['by_age_group'] = {str(k): int(v) for k, v in age_summary.items()}
            
            return classified
        
        except Exception as e:
            raise Exception(f"Error classifying data: {str(e)}")
    
    def apply_filters(self, df: pd.DataFrame, filters: Dict[str, Any]) -> pd.DataFrame:
        """Apply filters to dataframe based on user selection"""
        try:
            filtered_df = df.copy()
            
            if 'date' in filters and filters['date']:
                filtered_df = filtered_df[
                    filtered_df['date'].dt.strftime('%Y-%m-%d') == filters['date']
                ]
            
            if 'state' in filters and filters['state']:
                filtered_df = filtered_df[filtered_df['state'] == filters['state']]
            
            if 'district' in filters and filters['district']:
                filtered_df = filtered_df[filtered_df['district'] == filters['district']]
            
            if 'pin_code' in filters and filters['pin_code']:
                filtered_df = filtered_df[filtered_df['pin_code'] == filters['pin_code']]
            
            if 'age_group' in filters and filters['age_group']:
                filtered_df = filtered_df[filtered_df['age_group'] == filters['age_group']]
            
            return filtered_df
        
        except Exception as e:
            raise Exception(f"Error applying filters: {str(e)}")
    
    def prepare_chart_data(self, df: pd.DataFrame, filters: Dict[str, Any]) -> Dict[str, Any]:
        """Prepare data for various chart visualizations"""
        try:
            filtered_df = self.apply_filters(df, filters)
            
            chart_data = {
                'age_group_distribution': {
                    'labels': [],
                    'values': []
                },
                'state_distribution': {
                    'labels': [],
                    'values': []
                },
                'district_distribution': {
                    'labels': [],
                    'values': []
                },
                'time_series': {
                    'labels': [],
                    'values': []
                }
            }
            
            # Age group distribution
            age_counts = filtered_df['age_group'].value_counts()
            chart_data['age_group_distribution']['labels'] = age_counts.index.tolist()
            chart_data['age_group_distribution']['values'] = age_counts.values.tolist()
            
            # State distribution
            state_counts = filtered_df['state'].value_counts().head(10)  # Top 10
            chart_data['state_distribution']['labels'] = state_counts.index.tolist()
            chart_data['state_distribution']['values'] = state_counts.values.tolist()
            
            # District distribution
            district_counts = filtered_df['district'].value_counts().head(10)  # Top 10
            chart_data['district_distribution']['labels'] = district_counts.index.tolist()
            chart_data['district_distribution']['values'] = district_counts.values.tolist()
            
            # Time series (records per month)
            if 'date' in filtered_df.columns:
                time_series = filtered_df.groupby(filtered_df['date'].dt.to_period('M')).size()
                chart_data['time_series']['labels'] = time_series.index.astype(str).tolist()
                chart_data['time_series']['values'] = time_series.values.tolist()
            
            return chart_data
        
        except Exception as e:
            raise Exception(f"Error preparing chart data: {str(e)}")
    
    def prepare_map_data(self, df: pd.DataFrame, filters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Prepare data for map visualization with coordinates"""
        try:
            filtered_df = self.apply_filters(df, filters)
            
            # Group by state and district
            map_data = []
            
            # Aggregate by district
            district_summary = filtered_df.groupby(['state', 'district']).agg({
                'pin_code': 'count'
            }).reset_index()
            
            district_summary.columns = ['state', 'district', 'count']
            
            # Convert to list of dictionaries
            for _, row in district_summary.iterrows():
                map_data.append({
                    'state': row['state'],
                    'district': row['district'],
                    'count': int(row['count']),
                    'coordinates': self._get_coordinates(row['state'], row['district'])
                })
            
            return map_data
        
        except Exception as e:
            raise Exception(f"Error preparing map data: {str(e)}")
    
    def _get_coordinates(self, state: str, district: str) -> Dict[str, float]:
        """
        Get approximate coordinates for Indian states and districts
        This is a simplified version - in production, use a proper geocoding service
        """
        # Sample coordinates for major Indian states (centroids)
        state_coords = {
            'Maharashtra': {'lat': 19.7515, 'lng': 75.7139},
            'Karnataka': {'lat': 15.3173, 'lng': 75.7139},
            'Tamil Nadu': {'lat': 11.1271, 'lng': 78.6569},
            'Uttar Pradesh': {'lat': 26.8467, 'lng': 80.9462},
            'Gujarat': {'lat': 22.2587, 'lng': 71.1924},
            'Rajasthan': {'lat': 27.0238, 'lng': 74.2179},
            'West Bengal': {'lat': 22.9868, 'lng': 87.8550},
            'Madhya Pradesh': {'lat': 22.9734, 'lng': 78.6569},
            'Andhra Pradesh': {'lat': 15.9129, 'lng': 79.7400},
            'Telangana': {'lat': 18.1124, 'lng': 79.0193},
            'Bihar': {'lat': 25.0961, 'lng': 85.3131},
            'Odisha': {'lat': 20.9517, 'lng': 85.0985},
            'Kerala': {'lat': 10.8505, 'lng': 76.2711},
            'Haryana': {'lat': 29.0588, 'lng': 76.0856},
            'Punjab': {'lat': 31.1471, 'lng': 75.3412},
            'Assam': {'lat': 26.2006, 'lng': 92.9376},
            'Jharkhand': {'lat': 23.6102, 'lng': 85.2799},
            'Chhattisgarh': {'lat': 21.2787, 'lng': 81.8661},
            'Delhi': {'lat': 28.7041, 'lng': 77.1025}
        }
        
        # Return state coordinates (add random offset for district variation)
        coords = state_coords.get(state, {'lat': 20.5937, 'lng': 78.9629})  # India center as default
        
        # Add small random offset for different districts
        import random
        coords['lat'] += random.uniform(-0.5, 0.5)
        coords['lng'] += random.uniform(-0.5, 0.5)
        
        return coords
