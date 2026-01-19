"""
Quick test to verify data consolidation works correctly
"""

import pandas as pd
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from data_processor import DataProcessor

def test_consolidation():
    """Test the data consolidation process"""
    print("Testing Aadhaar Data Consolidation...")
    print("=" * 60)
    
    # Load sample data
    try:
        bio_df = pd.read_csv('../sample_data/biometric_sample.csv')
        enr_df = pd.read_csv('../sample_data/enrollment_sample.csv')
        demo_df = pd.read_csv('../sample_data/demographic_sample.csv')
        
        print(f"✓ Loaded biometric data: {len(bio_df)} rows")
        print(f"✓ Loaded enrollment data: {len(enr_df)} rows")
        print(f"✓ Loaded demographic data: {len(demo_df)} rows")
        print()
        
        # Test consolidation
        processor = DataProcessor()
        consolidated = processor.consolidate_datasets(bio_df, enr_df, demo_df)
        
        print(f"✓ Consolidated dataset created: {len(consolidated)} rows")
        print(f"  Columns: {len(consolidated.columns)}")
        print()
        
        # Test classification
        classified = processor.classify_data(consolidated)
        
        print("✓ Data classified successfully!")
        print(f"  Unique dates: {len(classified['metadata']['unique_dates'])}")
        print(f"  Unique states: {len(classified['metadata']['unique_states'])}")
        print(f"  Unique districts: {len(classified['metadata']['unique_districts'])}")
        print(f"  Unique pin codes: {len(classified['metadata']['unique_pin_codes'])}")
        print(f"  Age groups: {len(classified['metadata']['age_groups'])}")
        print(f"  Total records: {classified['metadata']['total_records']}")
        print()
        
        # Test chart data preparation
        chart_data = processor.prepare_chart_data(consolidated, {})
        
        print("✓ Chart data prepared!")
        print(f"  Age groups: {len(chart_data['age_group_distribution']['labels'])} categories")
        print(f"  States: {len(chart_data['state_distribution']['labels'])} states")
        print(f"  Districts: {len(chart_data['district_distribution']['labels'])} districts")
        print()
        
        # Test map data preparation
        map_data = processor.prepare_map_data(consolidated, {})
        
        print(f"✓ Map data prepared: {len(map_data)} data points")
        print()
        
        # Sample hierarchy
        print("Sample Hierarchy Structure:")
        print("-" * 60)
        for i, date in enumerate(list(classified['hierarchy'].keys())[:2]):
            print(f"Date: {date}")
            for j, state in enumerate(list(classified['hierarchy'][date].keys())[:2]):
                print(f"  State: {state}")
                for k, district in enumerate(list(classified['hierarchy'][date][state].keys())[:2]):
                    district_info = classified['hierarchy'][date][state][district]
                    print(f"    District: {district}")
                    print(f"      Records: {district_info['total_records']}")
                    print(f"      Pin Codes: {', '.join(district_info['pin_codes'][:3])}")
        
        print()
        print("=" * 60)
        print("✓ ALL TESTS PASSED!")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"✗ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    success = test_consolidation()
    sys.exit(0 if success else 1)
