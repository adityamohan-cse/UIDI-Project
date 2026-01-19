"""
Aadhaar Data Analytics Dashboard - Flask Backend API
Main application entry point with REST API endpoints
"""

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
import io
from datetime import datetime
from data_processor import DataProcessor
from ml_analyzer import MLAnalyzer

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'csv', 'xlsx', 'xls'}
MAX_CONTENT_LENGTH = 100 * 1024 * 1024  # 100MB max file size

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# In-memory storage for datasets (no database)
data_store = {
    'biometric': None,
    'enrollment': None,
    'demographic': None,
    'consolidated': None,
    'ml_insights': None
}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'message': 'Aadhaar Analytics API is running'
    })


@app.route('/api/upload/<dataset_type>', methods=['POST'])
def upload_dataset(dataset_type):
    """
    Upload dataset endpoint
    dataset_type: biometric, enrollment, or demographic
    """
    if dataset_type not in ['biometric', 'enrollment', 'demographic']:
        return jsonify({'error': 'Invalid dataset type'}), 400
    
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file format. Use CSV or Excel files'}), 400
    
    try:
        # Save file temporarily
        filename = secure_filename(f"{dataset_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}")
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Process the uploaded file
        processor = DataProcessor()
        df = processor.load_file(filepath)
        
        # Validate required columns
        required_columns = ['date', 'state', 'district']
        if not all(col in df.columns for col in required_columns):
            os.remove(filepath)
            return jsonify({
                'error': f'Missing required columns. File must contain: {", ".join(required_columns)}'
            }), 400
        
        # Store in memory
        data_store[dataset_type] = {
            'dataframe': df,
            'filename': file.filename,
            'filepath': filepath,
            'uploaded_at': datetime.now().isoformat(),
            'rows': len(df),
            'columns': list(df.columns)
        }
        
        return jsonify({
            'success': True,
            'dataset_type': dataset_type,
            'filename': file.filename,
            'rows': len(df),
            'columns': list(df.columns),
            'message': f'{dataset_type.capitalize()} dataset uploaded successfully'
        })
    
    except Exception as e:
        return jsonify({'error': f'Error processing file: {str(e)}'}), 500


@app.route('/api/datasets/status', methods=['GET'])
def get_datasets_status():
    """Get upload status of all three datasets"""
    status = {}
    for dataset_type in ['biometric', 'enrollment', 'demographic']:
        if data_store[dataset_type]:
            status[dataset_type] = {
                'uploaded': True,
                'filename': data_store[dataset_type]['filename'],
                'rows': data_store[dataset_type]['rows'],
                'columns': data_store[dataset_type]['columns'],
                'uploaded_at': data_store[dataset_type]['uploaded_at']
            }
        else:
            status[dataset_type] = {'uploaded': False}
    
    # Check if consolidation is possible
    all_uploaded = all(data_store[dt] is not None for dt in ['biometric', 'enrollment', 'demographic'])
    status['can_consolidate'] = all_uploaded
    status['is_consolidated'] = data_store['consolidated'] is not None
    
    return jsonify(status)


@app.route('/api/consolidate', methods=['POST'])
def consolidate_datasets():
    """Consolidate all three datasets into one unified dataset"""
    try:
        print("\n" + "="*60)
        print("CONSOLIDATION REQUEST RECEIVED")
        print("="*60)
        
        # Check if all datasets are uploaded
        if not all(data_store[dt] is not None for dt in ['biometric', 'enrollment', 'demographic']):
            print("ERROR: Not all datasets uploaded")
            return jsonify({'error': 'All three datasets must be uploaded first'}), 400
        
        print("✓ All datasets present")
        
        # Get dataframes
        biometric_df = data_store['biometric']['dataframe']
        enrollment_df = data_store['enrollment']['dataframe']
        demographic_df = data_store['demographic']['dataframe']
        
        print(f"✓ Biometric: {len(biometric_df)} rows")
        print(f"✓ Enrollment: {len(enrollment_df)} rows")
        print(f"✓ Demographic: {len(demographic_df)} rows")
        
        # Consolidate using DataProcessor
        print("\nStarting consolidation...")
        processor = DataProcessor()
        consolidated_df = processor.consolidate_datasets(
            biometric_df, 
            enrollment_df, 
            demographic_df
        )
        
        print(f"✓ Consolidated: {len(consolidated_df)} rows, {len(consolidated_df.columns)} columns")
        
        # Classify and aggregate data
        print("\nClassifying data...")
        classified_data = processor.classify_data(consolidated_df)
        
        print(f"✓ Classification complete")
        print(f"  - Dates: {len(classified_data['metadata']['unique_dates'])}")
        print(f"  - States: {len(classified_data['metadata']['unique_states'])}")
        print(f"  - Districts: {len(classified_data['metadata']['unique_districts'])}")
        print(f"  - Total records: {classified_data['metadata']['total_records']:,}")
        
        # Store consolidated data
        data_store['consolidated'] = {
            'dataframe': consolidated_df,
            'classified': classified_data,
            'created_at': datetime.now().isoformat(),
            'total_rows': len(consolidated_df)
        }
        
        # Save consolidated data to CSV file
        output_dir = 'output'
        os.makedirs(output_dir, exist_ok=True)
        consolidated_file = os.path.join(output_dir, f'consolidated_aadhaar_data_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv')
        consolidated_df.to_csv(consolidated_file, index=False)
        print(f"✓ Consolidated data saved to: {consolidated_file}")
        
        print("\n✓ CONSOLIDATION SUCCESSFUL!")
        print("="*60 + "\n")
        
        return jsonify({
            'success': True,
            'message': 'Datasets consolidated successfully',
            'total_rows': len(consolidated_df),
            'unique_dates': classified_data['metadata']['unique_dates'],
            'unique_states': classified_data['metadata']['unique_states'],
            'unique_districts': classified_data['metadata']['unique_districts'],
            'consolidated_file': consolidated_file
        })
    
    except Exception as e:
        print(f"\n✗ CONSOLIDATION FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        print("="*60 + "\n")
        return jsonify({'error': f'Error consolidating datasets: {str(e)}'}), 500


@app.route('/api/analyze', methods=['POST'])
def run_ml_analysis():
    """Run ML analysis on consolidated dataset"""
    try:
        if data_store['consolidated'] is None:
            return jsonify({'error': 'No consolidated dataset available. Consolidate first.'}), 400
        
        consolidated_df = data_store['consolidated']['dataframe']
        
        # Run ML analysis
        analyzer = MLAnalyzer()
        ml_insights = analyzer.analyze(consolidated_df)
        
        # Store ML insights
        data_store['ml_insights'] = ml_insights
        
        return jsonify({
            'success': True,
            'message': 'ML analysis completed',
            'insights': ml_insights
        })
    
    except Exception as e:
        return jsonify({'error': f'Error in ML analysis: {str(e)}'}), 500


@app.route('/api/data/hierarchy', methods=['GET'])
def get_hierarchical_data():
    """Get hierarchical data for dashboard navigation"""
    try:
        if data_store['consolidated'] is None:
            return jsonify({'error': 'No consolidated dataset available'}), 400
        
        classified_data = data_store['consolidated']['classified']
        return jsonify(classified_data)
    
    except Exception as e:
        return jsonify({'error': f'Error retrieving data: {str(e)}'}), 500


@app.route('/api/data/filter', methods=['POST'])
def filter_data():
    """Filter data based on date, state, district, pin code"""
    try:
        if data_store['consolidated'] is None:
            return jsonify({'error': 'No consolidated dataset available'}), 400
        
        filters = request.json
        consolidated_df = data_store['consolidated']['dataframe']
        
        processor = DataProcessor()
        filtered_df = processor.apply_filters(consolidated_df, filters)
        
        # Convert to JSON-serializable format
        result = filtered_df.to_dict(orient='records')
        
        return jsonify({
            'success': True,
            'data': result,
            'total_records': len(result)
        })
    
    except Exception as e:
        return jsonify({'error': f'Error filtering data: {str(e)}'}), 500


@app.route('/api/export/excel', methods=['POST'])
def export_excel():
    """Export consolidated dataset as Excel file with filters applied"""
    try:
        if data_store['consolidated'] is None:
            return jsonify({'error': 'No consolidated dataset available'}), 400
        
        filters = request.json or {}
        consolidated_df = data_store['consolidated']['dataframe']
        
        # Apply filters if provided
        processor = DataProcessor()
        filtered_df = processor.apply_filters(consolidated_df, filters)
        
        # Create Excel file in memory
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            filtered_df.to_excel(writer, sheet_name='Consolidated Data', index=False)
        
        output.seek(0)
        
        return send_file(
            output,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name=f'aadhaar_consolidated_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
        )
    
    except Exception as e:
        return jsonify({'error': f'Error exporting Excel: {str(e)}'}), 500


@app.route('/api/export/csv', methods=['POST'])
def export_csv():
    """Export consolidated dataset as CSV file with filters applied"""
    try:
        if data_store['consolidated'] is None:
            return jsonify({'error': 'No consolidated dataset available'}), 400
        
        filters = request.json or {}
        consolidated_df = data_store['consolidated']['dataframe']
        
        # Apply filters if provided
        processor = DataProcessor()
        filtered_df = processor.apply_filters(consolidated_df, filters)
        
        # Create CSV file in memory
        output = io.StringIO()
        filtered_df.to_csv(output, index=False)
        output.seek(0)
        
        return send_file(
            io.BytesIO(output.getvalue().encode()),
            mimetype='text/csv',
            as_attachment=True,
            download_name=f'aadhaar_consolidated_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        )
    
    except Exception as e:
        return jsonify({'error': f'Error exporting CSV: {str(e)}'}), 500


@app.route('/api/visualization/charts', methods=['POST'])
def get_chart_data():
    """Get data formatted for charts based on filters"""
    try:
        if data_store['consolidated'] is None:
            print("ERROR: No consolidated dataset available for charts")
            return jsonify({'error': 'No consolidated dataset available. Please consolidate datasets first.'}), 400
        
        filters = request.json or {}
        consolidated_df = data_store['consolidated']['dataframe']
        
        processor = DataProcessor()
        chart_data = processor.prepare_chart_data(consolidated_df, filters)
        
        return jsonify({
            'success': True,
            'charts': chart_data
        })
    
    except Exception as e:
        print(f"ERROR in get_chart_data: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Error preparing chart data: {str(e)}'}), 500


@app.route('/api/visualization/map', methods=['POST'])
def get_map_data():
    """Get data formatted for map visualization"""
    try:
        if data_store['consolidated'] is None:
            print("ERROR: No consolidated dataset available for map")
            return jsonify({'error': 'No consolidated dataset available. Please consolidate datasets first.'}), 400
        
        filters = request.json or {}
        consolidated_df = data_store['consolidated']['dataframe']
        
        processor = DataProcessor()
        map_data = processor.prepare_map_data(consolidated_df, filters)
        
        return jsonify({
            'success': True,
            'map_data': map_data
        })
    
    except Exception as e:
        print(f"ERROR in get_map_data: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Error preparing map data: {str(e)}'}), 500


if __name__ == '__main__':
    import pandas as pd
    print("=" * 60)
    print("Aadhaar Data Analytics Dashboard - Backend API")
    print("=" * 60)
    print(f"Server starting on http://localhost:5000")
    print("API Endpoints available:")
    print("  - POST /api/upload/<dataset_type>")
    print("  - GET  /api/datasets/status")
    print("  - POST /api/consolidate")
    print("  - POST /api/analyze")
    print("  - GET  /api/data/hierarchy")
    print("  - POST /api/data/filter")
    print("  - GET  /api/export/excel")
    print("  - GET  /api/export/csv")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)
