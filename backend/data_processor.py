"""
Data Processing Module - Adapted for Real Aadhaar Data
Handles loading, merging, consolidation, and classification of Aadhaar datasets
Works with actual data structure: pincode, bio_age_5_17, bio_age_17_, demo_age_5_17, demo_age_17_
"""

import pandas as pd
import numpy as np
from datetime import datetime
from typing import Dict, List, Any


class DataProcessor:
    """Processes and consolidates Aadhaar datasets"""
    
    def __init__(self):
        self.common_columns = ['date', 'state', 'district', 'pin_code']
    
    def load_file(self, filepath: str) -> pd.DataFrame:
        """Load CSV or Excel file into pandas DataFrame"""
        try:
            if filepath.endswith('.csv'):
                df = pd.read_csv(filepath, low_memory=False)
            elif filepath.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(filepath)
            else:
                raise ValueError("Unsupported file format")
            
            # Standardize column names but preserve pincode
            df.columns = df.columns.str.strip()
            
            # Rename pincode to pin_code for consistency
            if 'pincode' in df.columns:
                df.rename(columns={'pincode': 'pin_code'}, inplace=True)
            
            # Parse date column
            if 'date' in df.columns:
                df['date'] = pd.to_datetime(df['date'], format='%d-%m-%Y', errors='coerce')
            
            return df
        
        except Exception as e:
            raise Exception(f"Error loading file: {str(e)}")
    
    def consolidate_datasets(self, biometric_df: pd.DataFrame, 
                           enrollment_df: pd.DataFrame, 
                           demographic_df: pd.DataFrame) -> pd.DataFrame:
        """
        Consolidate three datasets into one unified dataset
        Merges on common columns: date, state, district, pin_code
        Handles real data structure with bio_age_5_17, bio_age_17_, etc.
        """
        try:
            # Create copies
            biometric_df = biometric_df.copy()
            enrollment_df = enrollment_df.copy()
            demographic_df = demographic_df.copy()
            
            # Standardize column names
            for df in [biometric_df, enrollment_df, demographic_df]:
                if 'pincode' in df.columns:
                    df.rename(columns={'pincode': 'pin_code'}, inplace=True)
            
            # Standardize date format
            for df in [biometric_df, enrollment_df, demographic_df]:
                if 'date' in df.columns:
                    df['date'] = pd.to_datetime(df['date'], format='%d-%m-%Y', errors='coerce')
            
            # Convert pin_code to string for consistent merging
            for df in [biometric_df, enrollment_df, demographic_df]:
                if 'pin_code' in df.columns:
                    df['pin_code'] = df['pin_code'].astype(str).str.strip()
            
            # Clean state and district columns
            for df in [biometric_df, enrollment_df, demographic_df]:
                if 'state' in df.columns:
                    df['state'] = df['state'].astype(str).str.strip()
                if 'district' in df.columns:
                    df['district'] = df['district'].astype(str).str.strip()
            
            # Merge keys (no age_group - merging on location and date only)
            merge_keys = ['date', 'state', 'district', 'pin_code']
            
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
            
            # Calculate total counts for age groups from all sources
            # Age group 5-17 (children)
            age_5_17_cols = []
            if 'bio_age_5_17_bio' in consolidated_df.columns:
                age_5_17_cols.append('bio_age_5_17_bio')
            elif 'bio_age_5_17' in consolidated_df.columns:
                age_5_17_cols.append('bio_age_5_17')
                
            if 'bio_age_5_17_enr' in consolidated_df.columns:
                age_5_17_cols.append('bio_age_5_17_enr')
                
            if 'demo_age_5_17' in consolidated_df.columns:
                age_5_17_cols.append('demo_age_5_17')
            elif 'demo_age_5_17_demo' in consolidated_df.columns:
                age_5_17_cols.append('demo_age_5_17_demo')
            
            # Age group 17+ (adults)
            age_17_plus_cols = []
            if 'bio_age_17__bio' in consolidated_df.columns:
                age_17_plus_cols.append('bio_age_17__bio')
            elif 'bio_age_17_' in consolidated_df.columns:
                age_17_plus_cols.append('bio_age_17_')
                
            if 'bio_age_17__enr' in consolidated_df.columns:
                age_17_plus_cols.append('bio_age_17__enr')
                
            if 'demo_age_17_' in consolidated_df.columns:
                age_17_plus_cols.append('demo_age_17_')
            elif 'demo_age_17__demo' in consolidated_df.columns:
                age_17_plus_cols.append('demo_age_17__demo')
            
            # Sum age columns (fill NaN with 0 first)
            if age_5_17_cols:
                consolidated_df['total_age_5_17'] = consolidated_df[age_5_17_cols].fillna(0).sum(axis=1)
            else:
                consolidated_df['total_age_5_17'] = 0
                
            if age_17_plus_cols:
                consolidated_df['total_age_17_plus'] = consolidated_df[age_17_plus_cols].fillna(0).sum(axis=1)
            else:
                consolidated_df['total_age_17_plus'] = 0
            
            # Create age_group column based on which age category has more records
            def determine_age_group(row):
                if row['total_age_5_17'] > row['total_age_17_plus']:
                    return '5-17'
                elif row['total_age_17_plus'] > row['total_age_5_17']:
                    return '17+'
                elif row['total_age_5_17'] > 0:  # Both equal and > 0
                    return 'Mixed'
                else:
                    return 'Unknown'
            
            consolidated_df['age_group'] = consolidated_df.apply(determine_age_group, axis=1)
            
            # Fill missing values appropriately
            consolidated_df['pin_code'] = consolidated_df['pin_code'].fillna('Unknown')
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
            
            # Calculate total records per row
            consolidated_df['total_records'] = consolidated_df['total_age_5_17'] + consolidated_df['total_age_17_plus']
            
            # Track dataset sources - calculate records from each dataset
            print("DEBUG: All columns in consolidated dataframe:")
            print(consolidated_df.columns.tolist())
            
            # Biometric records - columns with _bio suffix
            biometric_cols = [col for col in consolidated_df.columns if col.endswith('_bio') and ('age_5_17' in col or 'age_17_' in col)]
            print(f"DEBUG: Biometric columns found: {biometric_cols}")
            if biometric_cols:
                consolidated_df['biometric_records'] = consolidated_df[biometric_cols].fillna(0).sum(axis=1)
            else:
                consolidated_df['biometric_records'] = 0
            
            # Enrollment records - columns with _enr suffix
            enrollment_cols = [col for col in consolidated_df.columns if col.endswith('_enr') and ('age_5_17' in col or 'age_17_' in col)]
            print(f"DEBUG: Enrollment columns found: {enrollment_cols}")
            if enrollment_cols:
                consolidated_df['enrollment_records'] = consolidated_df[enrollment_cols].fillna(0).sum(axis=1)
            else:
                consolidated_df['enrollment_records'] = 0
            
            # Demographic records - columns with _demo suffix OR starting with demo_ (without suffix)
            demographic_cols = [col for col in consolidated_df.columns 
                              if (col.endswith('_demo') or (col.startswith('demo_') and not col.endswith('_bio') and not col.endswith('_enr')))
                              and ('age_5_17' in col or 'age_17_' in col)]
            print(f"DEBUG: Demographic columns found: {demographic_cols}")
            if demographic_cols:
                consolidated_df['demographic_records'] = consolidated_df[demographic_cols].fillna(0).sum(axis=1)
            else:
                consolidated_df['demographic_records'] = 0
            
            # Print summary of records
            print(f"DEBUG: Total biometric records: {consolidated_df['biometric_records'].sum():,.0f}")
            print(f"DEBUG: Total enrollment records: {consolidated_df['enrollment_records'].sum():,.0f}")
            print(f"DEBUG: Total demographic records: {consolidated_df['demographic_records'].sum():,.0f}")
            
            # Calculate coverage percentages
            total_rows = len(consolidated_df)
            bio_coverage = (consolidated_df['biometric_records'] > 0).sum() / total_rows * 100
            enr_coverage = (consolidated_df['enrollment_records'] > 0).sum() / total_rows * 100
            demo_coverage = (consolidated_df['demographic_records'] > 0).sum() / total_rows * 100
            
            print(f"\nDEBUG: Dataset Coverage:")
            print(f"  - Biometric: {bio_coverage:.1f}% of locations have data")
            print(f"  - Enrollment: {enr_coverage:.1f}% of locations have data")
            print(f"  - Demographic: {demo_coverage:.1f}% of locations have data")
            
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
            
            # Remove rows with invalid dates
            df = df[df['date'].notna()].copy()
            
            # Get unique values (exclude Unknown/empty)
            unique_dates = sorted([d for d in df['date'].dt.strftime('%Y-%m-%d').unique() if pd.notna(d)])
            unique_months = sorted([m for m in df['date'].dt.strftime('%Y-%m').unique() if pd.notna(m)])
            unique_states = sorted([s for s in df['state'].unique() if pd.notna(s) and s != '' and s != 'Unknown'])
            unique_districts = sorted([d for d in df['district'].unique() if pd.notna(d) and d != '' and d != 'Unknown'])
            unique_pin_codes = sorted([p for p in df['pin_code'].unique() if pd.notna(p) and p != '' and p != 'Unknown'])
            
            # Age groups from our data
            age_groups = ['5-17', '17+', 'Mixed']
            
            classified = {
                'hierarchy': {},
                'metadata': {
                    'unique_dates': unique_dates,
                    'unique_months': unique_months,
                    'unique_states': unique_states,
                    'unique_districts': unique_districts,
                    'unique_pin_codes': unique_pin_codes,
                    'age_groups': age_groups,
                    'total_records': int(df['total_records'].sum())
                },
                'summary': {}
            }
            
            # Build hierarchical structure
            for date in unique_dates:
                date_data = df[df['date'].dt.strftime('%Y-%m-%d') == date]
                if len(date_data) == 0:
                    continue
                    
                classified['hierarchy'][date] = {}
                
                for state in date_data['state'].unique():
                    if pd.isna(state) or state == '' or state == 'Unknown':
                        continue
                    state_data = date_data[date_data['state'] == state]
                    classified['hierarchy'][date][state] = {}
                    
                    for district in state_data['district'].unique():
                        if pd.isna(district) or district == '' or district == 'Unknown':
                            continue
                        district_data = state_data[state_data['district'] == district]
                        
                        # Get pin codes for this district
                        pin_codes = [str(p) for p in district_data['pin_code'].unique() 
                                   if pd.notna(p) and str(p) != '' and str(p) != 'Unknown']
                        
                        # Age group distribution
                        age_dist = {
                            '5-17': int(district_data['total_age_5_17'].sum()),
                            '17+': int(district_data['total_age_17_plus'].sum())
                        }
                        
                        # Dataset source breakdown
                        dataset_breakdown = {
                            'biometric': int(district_data['biometric_records'].sum()),
                            'enrollment': int(district_data['enrollment_records'].sum()),
                            'demographic': int(district_data['demographic_records'].sum())
                        }
                        
                        classified['hierarchy'][date][state][district] = {
                            'pin_codes': sorted(pin_codes),
                            'total_records': int(district_data['total_records'].sum()),
                            'age_group_distribution': age_dist,
                            'dataset_breakdown': dataset_breakdown
                        }
            
            # Create summary statistics by state
            state_summary = df.groupby('state').agg({
                'district': 'nunique',
                'pin_code': 'nunique',
                'total_records': 'sum'
            }).to_dict()
            
            classified['summary']['by_state'] = {}
            for idx, state in enumerate(df['state'].unique()):
                if state != 'Unknown' and pd.notna(state):
                    classified['summary']['by_state'][state] = {
                        'unique_districts': int(state_summary['district'].get(state, 0)),
                        'unique_pins': int(state_summary['pin_code'].get(state, 0)),
                        'total_records': int(state_summary['total_records'].get(state, 0))
                    }
            
            # Summary by district
            district_summary = df.groupby(['state', 'district'])['total_records'].sum().to_dict()
            classified['summary']['by_district'] = {f"{k[0]}-{k[1]}": int(v) 
                                                    for k, v in district_summary.items()
                                                    if k[0] != 'Unknown' and k[1] != 'Unknown'}
            
            # Summary by age group
            age_summary = {
                '5-17 (Children)': int(df['total_age_5_17'].sum()),
                '17+ (Adults)': int(df['total_age_17_plus'].sum())
            }
            classified['summary']['by_age_group'] = age_summary
            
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
            
            if 'month' in filters and filters['month']:
                filtered_df = filtered_df[
                    filtered_df['date'].dt.strftime('%Y-%m') == filters['month']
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
                    'labels': ['Children (5-17)', 'Adults (17+)'],
                    'values': [
                        int(filtered_df['total_age_5_17'].sum()),
                        int(filtered_df['total_age_17_plus'].sum())
                    ]
                },
                'dataset_source_distribution': {
                    'labels': ['Biometric Data', 'Enrollment Data', 'Demographic Data'],
                    'values': [
                        int(filtered_df['biometric_records'].sum()),
                        int(filtered_df['enrollment_records'].sum()),
                        int(filtered_df['demographic_records'].sum())
                    ]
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
            
            # State distribution (top 10 by total records)
            state_counts = filtered_df.groupby('state')['total_records'].sum().sort_values(ascending=False).head(10)
            chart_data['state_distribution']['labels'] = state_counts.index.tolist()
            chart_data['state_distribution']['values'] = [int(v) for v in state_counts.values.tolist()]
            
            # District distribution (top 10 by total records)
            district_counts = filtered_df.groupby('district')['total_records'].sum().sort_values(ascending=False).head(10)
            chart_data['district_distribution']['labels'] = district_counts.index.tolist()
            chart_data['district_distribution']['values'] = [int(v) for v in district_counts.values.tolist()]
            
            # Time series (records per day)
            if 'date' in filtered_df.columns and len(filtered_df) > 0:
                time_series = filtered_df.groupby(filtered_df['date'].dt.strftime('%Y-%m-%d'))['total_records'].sum().sort_index()
                chart_data['time_series']['labels'] = time_series.index.tolist()
                chart_data['time_series']['values'] = [int(v) for v in time_series.values.tolist()]
            
            return chart_data
        
        except Exception as e:
            raise Exception(f"Error preparing chart data: {str(e)}")
    
    def prepare_map_data(self, df: pd.DataFrame, filters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Prepare data for map visualization with coordinates"""
        try:
            filtered_df = self.apply_filters(df, filters)
            
            # Group by state and district
            map_data = []
            
            # Aggregate by district with dataset breakdown
            district_summary = filtered_df.groupby(['state', 'district']).agg({
                'total_records': 'sum',
                'biometric_records': 'sum',
                'enrollment_records': 'sum',
                'demographic_records': 'sum'
            }).reset_index()
            
            # Convert to list of dictionaries
            for _, row in district_summary.iterrows():
                if row['state'] != 'Unknown' and row['district'] != 'Unknown':
                    map_data.append({
                        'state': row['state'],
                        'district': row['district'],
                        'count': int(row['total_records']),
                        'biometric': int(row['biometric_records']),
                        'enrollment': int(row['enrollment_records']),
                        'demographic': int(row['demographic_records']),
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
            'Delhi': {'lat': 28.7041, 'lng': 77.1025},
            'Uttarakhand': {'lat': 30.0668, 'lng': 79.0193},
            'Himachal Pradesh': {'lat': 31.1048, 'lng': 77.1734},
            'Tripura': {'lat': 23.9408, 'lng': 91.9882},
            'Meghalaya': {'lat': 25.4670, 'lng': 91.3662},
            'Manipur': {'lat': 24.6637, 'lng': 93.9063},
            'Nagaland': {'lat': 26.1584, 'lng': 94.5624},
            'Goa': {'lat': 15.2993, 'lng': 74.1240},
            'Arunachal Pradesh': {'lat': 28.2180, 'lng': 94.7278},
            'Mizoram': {'lat': 23.1645, 'lng': 92.9376},
            'Sikkim': {'lat': 27.5330, 'lng': 88.5122}
        }
        
        # Return state coordinates (add random offset for district variation)
        coords = state_coords.get(state, {'lat': 20.5937, 'lng': 78.9629})  # India center as default
        
        # Add small random offset for different districts
        import random
        random.seed(hash(district))  # Consistent offset for same district
        coords_copy = coords.copy()
        coords_copy['lat'] += random.uniform(-1.0, 1.0)
        coords_copy['lng'] += random.uniform(-1.0, 1.0)
        
        return coords_copy
