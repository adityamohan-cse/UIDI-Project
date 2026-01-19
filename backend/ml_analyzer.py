"""
Machine Learning Analysis Module
Performs clustering, anomaly detection, and predictive analytics on Aadhaar data
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.cluster import KMeans
from sklearn.ensemble import IsolationForest
from typing import Dict, Any, List


class MLAnalyzer:
    """ML-powered analysis for Aadhaar datasets"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.label_encoders = {}
    
    def analyze(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Run comprehensive ML analysis on consolidated dataset
        Returns insights including clusters, anomalies, and patterns
        """
        try:
            insights = {
                'district_clustering': self._perform_district_clustering(df),
                'anomaly_detection': self._detect_anomalies(df),
                'age_group_patterns': self._analyze_age_patterns(df),
                'state_trends': self._analyze_state_trends(df),
                'recommendations': []
            }
            
            # Generate recommendations based on analysis
            insights['recommendations'] = self._generate_recommendations(insights)
            
            return insights
        
        except Exception as e:
            raise Exception(f"Error in ML analysis: {str(e)}")
    
    def _perform_district_clustering(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Cluster districts based on similar characteristics
        Uses K-Means clustering on district-level aggregated features
        """
        try:
            # Aggregate data by district
            district_features = df.groupby('district').agg({
                'pin_code': 'nunique',  # Number of unique pin codes
                'age_group': 'count'    # Total records
            }).reset_index()
            
            # Prepare features for clustering
            if len(district_features) < 3:
                return {
                    'message': 'Not enough districts for clustering (minimum 3 required)',
                    'clusters': []
                }
            
            X = district_features[['pin_code', 'age_group']].values
            
            # Normalize features
            X_scaled = self.scaler.fit_transform(X)
            
            # Determine optimal number of clusters (max 5 or num_districts/2)
            n_clusters = min(5, max(2, len(district_features) // 2))
            
            # Perform K-Means clustering
            kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
            district_features['cluster'] = kmeans.fit_predict(X_scaled)
            
            # Analyze clusters
            clusters = []
            for cluster_id in range(n_clusters):
                cluster_data = district_features[district_features['cluster'] == cluster_id]
                clusters.append({
                    'cluster_id': int(cluster_id),
                    'districts': cluster_data['district'].tolist(),
                    'num_districts': len(cluster_data),
                    'avg_pin_codes': float(cluster_data['pin_code'].mean()),
                    'avg_records': float(cluster_data['age_group'].mean()),
                    'characteristics': self._interpret_cluster(cluster_data)
                })
            
            return {
                'num_clusters': n_clusters,
                'clusters': clusters,
                'message': f'Districts grouped into {n_clusters} clusters based on similarity'
            }
        
        except Exception as e:
            return {
                'error': f'Clustering failed: {str(e)}',
                'clusters': []
            }
    
    def _detect_anomalies(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Detect anomalies in the dataset using Isolation Forest
        Identifies unusual patterns in data
        """
        try:
            # Create numerical features for anomaly detection
            # Encode categorical variables
            df_encoded = df.copy()
            
            categorical_cols = ['state', 'district', 'age_group']
            numerical_features = []
            
            for col in categorical_cols:
                if col in df_encoded.columns:
                    le = LabelEncoder()
                    df_encoded[f'{col}_encoded'] = le.fit_transform(df_encoded[col].astype(str))
                    numerical_features.append(f'{col}_encoded')
            
            if len(numerical_features) < 2:
                return {
                    'message': 'Insufficient features for anomaly detection',
                    'anomalies': []
                }
            
            # Prepare features
            X = df_encoded[numerical_features].values
            
            # Apply Isolation Forest
            iso_forest = IsolationForest(contamination=0.1, random_state=42)
            anomaly_labels = iso_forest.fit_predict(X)
            
            # Identify anomalies (-1 indicates anomaly)
            df_encoded['is_anomaly'] = anomaly_labels == -1
            anomalies = df_encoded[df_encoded['is_anomaly']]
            
            # Summarize anomalies by district
            anomaly_summary = anomalies.groupby('district').size().reset_index(name='count')
            anomaly_summary = anomaly_summary.sort_values('count', ascending=False).head(10)
            
            return {
                'total_anomalies': int(anomalies.shape[0]),
                'anomaly_percentage': float(anomalies.shape[0] / len(df) * 100),
                'top_anomalous_districts': [
                    {
                        'district': row['district'],
                        'anomaly_count': int(row['count'])
                    }
                    for _, row in anomaly_summary.iterrows()
                ],
                'message': f'Detected {int(anomalies.shape[0])} anomalous records ({float(anomalies.shape[0] / len(df) * 100):.2f}%)'
            }
        
        except Exception as e:
            return {
                'error': f'Anomaly detection failed: {str(e)}',
                'total_anomalies': 0
            }
    
    def _analyze_age_patterns(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Analyze age group distribution patterns"""
        try:
            age_analysis = {
                'distribution': df['age_group'].value_counts().to_dict(),
                'by_state': {},
                'dominant_age_groups': []
            }
            
            # Age distribution by state
            for state in df['state'].unique():
                state_data = df[df['state'] == state]
                age_dist = state_data['age_group'].value_counts().to_dict()
                dominant_age = state_data['age_group'].mode().values[0] if len(state_data) > 0 else 'Unknown'
                
                age_analysis['by_state'][state] = {
                    'distribution': age_dist,
                    'dominant_age_group': dominant_age
                }
            
            # Overall dominant age groups
            age_counts = df['age_group'].value_counts()
            age_analysis['dominant_age_groups'] = [
                {
                    'age_group': age,
                    'count': int(count),
                    'percentage': float(count / len(df) * 100)
                }
                for age, count in age_counts.head(5).items()
            ]
            
            return age_analysis
        
        except Exception as e:
            return {
                'error': f'Age pattern analysis failed: {str(e)}'
            }
    
    def _analyze_state_trends(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Analyze trends across different states"""
        try:
            state_trends = {
                'total_states': df['state'].nunique(),
                'state_statistics': []
            }
            
            # Calculate statistics per state
            for state in df['state'].unique():
                state_data = df[df['state'] == state]
                
                state_trends['state_statistics'].append({
                    'state': state,
                    'total_records': int(len(state_data)),
                    'unique_districts': int(state_data['district'].nunique()),
                    'unique_pin_codes': int(state_data['pin_code'].nunique()),
                    'dominant_age_group': state_data['age_group'].mode().values[0] if len(state_data) > 0 else 'Unknown'
                })
            
            # Sort by total records
            state_trends['state_statistics'] = sorted(
                state_trends['state_statistics'],
                key=lambda x: x['total_records'],
                reverse=True
            )
            
            return state_trends
        
        except Exception as e:
            return {
                'error': f'State trends analysis failed: {str(e)}'
            }
    
    def _interpret_cluster(self, cluster_data: pd.DataFrame) -> str:
        """Interpret cluster characteristics"""
        avg_pins = cluster_data['pin_code'].mean()
        avg_records = cluster_data['age_group'].mean()
        
        if avg_pins > 10 and avg_records > 100:
            return "High density urban areas"
        elif avg_pins > 5 and avg_records > 50:
            return "Medium density semi-urban areas"
        else:
            return "Low density rural areas"
    
    def _generate_recommendations(self, insights: Dict[str, Any]) -> List[str]:
        """Generate actionable recommendations based on ML insights"""
        recommendations = []
        
        # Clustering recommendations
        if 'district_clustering' in insights and 'clusters' in insights['district_clustering']:
            num_clusters = len(insights['district_clustering']['clusters'])
            recommendations.append(
                f"Districts grouped into {num_clusters} distinct categories - consider targeted policies for each cluster"
            )
        
        # Anomaly recommendations
        if 'anomaly_detection' in insights:
            anomaly_pct = insights['anomaly_detection'].get('anomaly_percentage', 0)
            if anomaly_pct > 5:
                recommendations.append(
                    f"High anomaly rate ({anomaly_pct:.1f}%) detected - review data quality and investigate outliers"
                )
        
        # Age pattern recommendations
        if 'age_group_patterns' in insights and 'dominant_age_groups' in insights['age_group_patterns']:
            dominant_ages = insights['age_group_patterns']['dominant_age_groups']
            if dominant_ages:
                top_age = dominant_ages[0]['age_group']
                recommendations.append(
                    f"Dominant age group is '{top_age}' - prioritize services for this demographic"
                )
        
        # State trends recommendations
        if 'state_trends' in insights and 'state_statistics' in insights['state_trends']:
            stats = insights['state_trends']['state_statistics']
            if stats:
                top_state = stats[0]['state']
                recommendations.append(
                    f"{top_state} has the highest enrollment - allocate additional resources accordingly"
                )
        
        if not recommendations:
            recommendations.append("Datasets successfully analyzed - explore visualizations for detailed insights")
        
        return recommendations
