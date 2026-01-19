"""
Test data consolidation with REAL Aadhaar data files
Tests with actual data structure from user's desktop
"""

import sys
sys.path.append('.')

from data_processor import DataProcessor
import pandas as pd

def test_real_data_consolidation():
    """Test consolidation with real user data"""
    
    print("\n" + "="*60)
    print("TESTING WITH REAL AADHAAR DATA")
    print("="*60 + "\n")
    
    processor = DataProcessor()
    
    # File paths
    biometric_file = r"C:\Users\LENOVO\OneDrive\Desktop\api_data_aadhar_biometric_1500000_1861108.csv"
    demographic_file = r"C:\Users\LENOVO\OneDrive\Desktop\api_data_aadhar_demographic_2000000_2071700.csv"
    enrollment_file = r"C:\Users\LENOVO\OneDrive\Desktop\merged_enrolment_data.csv"
    
    # Load datasets
    print("📂 Loading datasets...")
    try:
        print(f"   Loading biometric data...")
        biometric_df = processor.load_file(biometric_file)
        print(f"   ✓ Biometric: {len(biometric_df)} rows, {len(biometric_df.columns)} columns")
        print(f"     Columns: {list(biometric_df.columns)}")
        
        print(f"\n   Loading demographic data...")
        demographic_df = processor.load_file(demographic_file)
        print(f"   ✓ Demographic: {len(demographic_df)} rows, {len(demographic_df.columns)} columns")
        print(f"     Columns: {list(demographic_df.columns)}")
        
        print(f"\n   Loading enrollment data...")
        enrollment_df = processor.load_file(enrollment_file)
        print(f"   ✓ Enrollment: {len(enrollment_df)} rows, {len(enrollment_df.columns)} columns")
        print(f"     Columns: {list(enrollment_df.columns)}")
        
    except Exception as e:
        print(f"   ✗ Error loading files: {e}")
        return False
    
    # Consolidate datasets
    print(f"\n{'='*60}")
    print("🔄 Consolidating datasets...")
    print(f"{'='*60}\n")
    
    try:
        consolidated_df = processor.consolidate_datasets(
            biometric_df, 
            enrollment_df, 
            demographic_df
        )
        
        print(f"✓ Consolidated dataset created!")
        print(f"   Rows: {len(consolidated_df)}")
        print(f"   Columns: {len(consolidated_df.columns)}")
        print(f"\n   Key Statistics:")
        print(f"   - Unique dates: {consolidated_df['date'].nunique()}")
        print(f"   - Unique states: {consolidated_df['state'].nunique()}")
        print(f"   - Unique districts: {consolidated_df['district'].nunique()}")
        print(f"   - Unique pin codes: {consolidated_df['pin_code'].nunique()}")
        print(f"   - Total children (5-17): {int(consolidated_df['total_age_5_17'].sum()):,}")
        print(f"   - Total adults (17+): {int(consolidated_df['total_age_17_plus'].sum()):,}")
        print(f"   - Total records: {int(consolidated_df['total_records'].sum()):,}")
        
        # Show sample data
        print(f"\n   Sample data (first 3 rows):")
        print(consolidated_df[['date', 'state', 'district', 'pin_code', 'total_age_5_17', 'total_age_17_plus', 'total_records']].head(3))
        
    except Exception as e:
        print(f"✗ Error consolidating datasets: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # Classify data
    print(f"\n{'='*60}")
    print("📊 Classifying data hierarchically...")
    print(f"{'='*60}\n")
    
    try:
        classified = processor.classify_data(consolidated_df)
        
        print(f"✓ Data classified successfully!")
        print(f"\n   Metadata:")
        print(f"   - Unique dates: {len(classified['metadata']['unique_dates'])}")
        print(f"   - Unique states: {len(classified['metadata']['unique_states'])}")
        print(f"   - Unique districts: {len(classified['metadata']['unique_districts'])}")
        print(f"   - Unique pin codes: {len(classified['metadata']['unique_pin_codes'])}")
        print(f"   - Total records: {classified['metadata']['total_records']:,}")
        
        print(f"\n   Hierarchy structure:")
        print(f"   - Dates in hierarchy: {len(classified['hierarchy'])}")
        if classified['hierarchy']:
            first_date = list(classified['hierarchy'].keys())[0]
            print(f"   - States on {first_date}: {len(classified['hierarchy'][first_date])}")
            if classified['hierarchy'][first_date]:
                first_state = list(classified['hierarchy'][first_date].keys())[0]
                print(f"   - Districts in {first_state}: {len(classified['hierarchy'][first_date][first_state])}")
        
        print(f"\n   Top 5 states by records:")
        state_summary = classified['summary']['by_state']
        sorted_states = sorted(state_summary.items(), 
                              key=lambda x: x[1].get('total_records', 0), 
                              reverse=True)[:5]
        for state, stats in sorted_states:
            print(f"   - {state}: {stats.get('total_records', 0):,} records, " +
                  f"{stats.get('unique_districts', 0)} districts, " +
                  f"{stats.get('unique_pins', 0)} pins")
        
    except Exception as e:
        print(f"✗ Error classifying data: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # Prepare chart data
    print(f"\n{'='*60}")
    print("📈 Preparing chart data...")
    print(f"{'='*60}\n")
    
    try:
        chart_data = processor.prepare_chart_data(consolidated_df, {})
        
        print(f"✓ Chart data prepared!")
        print(f"\n   Age Distribution:")
        for label, value in zip(chart_data['age_group_distribution']['labels'], 
                                chart_data['age_group_distribution']['values']):
            print(f"   - {label}: {value:,}")
        
        print(f"\n   Top 5 States:")
        for label, value in zip(chart_data['state_distribution']['labels'][:5], 
                                chart_data['state_distribution']['values'][:5]):
            print(f"   - {label}: {value:,}")
        
        print(f"\n   Top 5 Districts:")
        for label, value in zip(chart_data['district_distribution']['labels'][:5], 
                                chart_data['district_distribution']['values'][:5]):
            print(f"   - {label}: {value:,}")
        
    except Exception as e:
        print(f"✗ Error preparing chart data: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # Prepare map data
    print(f"\n{'='*60}")
    print("🗺️  Preparing map data...")
    print(f"{'='*60}\n")
    
    try:
        map_data = processor.prepare_map_data(consolidated_df, {})
        
        print(f"✓ Map data prepared: {len(map_data)} data points")
        if map_data:
            print(f"\n   Sample map points (first 5):")
            for point in map_data[:5]:
                print(f"   - {point['state']}, {point['district']}: " +
                      f"{point['count']:,} records at " +
                      f"({point['coordinates']['lat']:.2f}, {point['coordinates']['lng']:.2f})")
        
    except Exception as e:
        print(f"✗ Error preparing map data: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # Final summary
    print(f"\n{'='*60}")
    print("✅ ALL TESTS PASSED!")
    print(f"{'='*60}\n")
    print("Your real data is now compatible with the dashboard!")
    print(f"\nYou can now:")
    print(f"1. Start the backend server")
    print(f"2. Start the frontend")
    print(f"3. Upload your three CSV files")
    print(f"4. Click 'Consolidate & Analyze Data'")
    print(f"5. Explore {classified['metadata']['total_records']:,} records in the dashboard!\n")
    
    return True

if __name__ == "__main__":
    success = test_real_data_consolidation()
    sys.exit(0 if success else 1)
