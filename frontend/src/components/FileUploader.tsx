import { useState } from 'react';
import { useDropzone } from 'react-dropzone';
import { Upload, CheckCircle, XCircle, Loader } from 'lucide-react';
import { uploadDataset, consolidateDatasets, getDatasetsStatus } from '../services/api';
import { useAppContext } from '../context/AppContext';
import './FileUploader.css';

interface FileUploaderProps {
  onComplete: () => void;
}

interface UploadState {
  biometric: { file: File | null; status: 'idle' | 'uploading' | 'success' | 'error'; message: string };
  enrollment: { file: File | null; status: 'idle' | 'uploading' | 'success' | 'error'; message: string };
  demographic: { file: File | null; status: 'idle' | 'uploading' | 'success' | 'error'; message: string };
}

const FileUploader = ({ onComplete }: FileUploaderProps) => {
  const { setDatasetsStatus, setError } = useAppContext();
  const [uploadState, setUploadState] = useState<UploadState>({
    biometric: { file: null, status: 'idle', message: '' },
    enrollment: { file: null, status: 'idle', message: '' },
    demographic: { file: null, status: 'idle', message: '' },
  });
  const [isConsolidating, setIsConsolidating] = useState(false);
  const [consolidationError, setConsolidationError] = useState<string | null>(null);
  const [retryCount, setRetryCount] = useState(0);

  const handleFileUpload = async (datasetType: keyof UploadState, file: File) => {
    setUploadState(prev => ({
      ...prev,
      [datasetType]: { file, status: 'uploading', message: 'Uploading...' }
    }));

    try {
      const response = await uploadDataset(file, datasetType);
      setUploadState(prev => ({
        ...prev,
        [datasetType]: { 
          file, 
          status: 'success', 
          message: `✓ ${response.rows} rows, ${response.columns.length} columns` 
        }
      }));
    } catch (error: any) {
      setUploadState(prev => ({
        ...prev,
        [datasetType]: { 
          file, 
          status: 'error', 
          message: error.response?.data?.error || 'Upload failed' 
        }
      }));
    }
  };

  const createDropzone = (datasetType: keyof UploadState, label: string) => {
    const { getRootProps, getInputProps, isDragActive } = useDropzone({
      onDrop: (acceptedFiles) => {
        if (acceptedFiles.length > 0) {
          handleFileUpload(datasetType, acceptedFiles[0]);
        }
      },
      accept: {
        'text/csv': ['.csv'],
        'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': ['.xlsx'],
        'application/vnd.ms-excel': ['.xls']
      },
      multiple: false,
      disabled: uploadState[datasetType].status === 'uploading'
    });

    const state = uploadState[datasetType];

    return (
      <div className="upload-card">
        <h3 className="upload-title">{label}</h3>
        <div
          {...getRootProps()}
          className={`dropzone ${isDragActive ? 'dropzone-active' : ''} ${
            state.status === 'success' ? 'dropzone-success' : ''
          } ${state.status === 'error' ? 'dropzone-error' : ''}`}
        >
          <input {...getInputProps()} />
          <div className="dropzone-content">
            {state.status === 'uploading' && (
              <>
                <Loader className="icon icon-spin" size={48} />
                <p>Uploading...</p>
              </>
            )}
            {state.status === 'success' && (
              <>
                <CheckCircle className="icon icon-success" size={48} />
                <p className="file-name">{state.file?.name}</p>
                <p className="file-info">{state.message}</p>
              </>
            )}
            {state.status === 'error' && (
              <>
                <XCircle className="icon icon-error" size={48} />
                <p className="error-message">{state.message}</p>
                <p className="retry-message">Click or drop to retry</p>
              </>
            )}
            {state.status === 'idle' && (
              <>
                <Upload className="icon" size={48} />
                <p>
                  {isDragActive
                    ? 'Drop the file here'
                    : 'Drag & drop or click to select file'}
                </p>
                <p className="file-types">CSV or Excel files (.csv, .xlsx, .xls)</p>
              </>
            )}
          </div>
        </div>
      </div>
    );
  };

  const allUploaded = Object.values(uploadState).every(state => state.status === 'success');

  const handleConsolidate = async (isRetry = false) => {
    const attemptNumber = isRetry ? retryCount + 1 : 1;
    console.log(`Starting consolidation (Attempt ${attemptNumber})...`);
    setIsConsolidating(true);
    setConsolidationError(null);
    setError(null);
    if (!isRetry) setRetryCount(0);

    try {
      console.log('Calling consolidateDatasets API...');
      // Consolidate datasets (this processes all the data)
      const result = await consolidateDatasets();
      console.log('Consolidation result:', result);
      
      // Show success message with file location
      if (result.consolidated_file) {
        console.log(`✓ Consolidated data saved to: ${result.consolidated_file}`);
      }
      
      // Get the updated status
      console.log('Getting datasets status...');
      const status = await getDatasetsStatus();
      console.log('Status:', status);
      setDatasetsStatus(status);
      
      // Wait a brief moment for smooth transition
      console.log('Consolidation complete! Redirecting to dashboard...');
      setTimeout(() => {
        setIsConsolidating(false);
        setRetryCount(0);
        // Navigate to dashboard
        onComplete();
      }, 500);
    } catch (error: any) {
      console.error('Consolidation error:', error);
      const errorMessage = error.response?.data?.error || error.message || 'Failed to consolidate datasets';
      console.error('Error message:', errorMessage);
      
      // Auto-retry up to 2 times for timeout errors
      if ((errorMessage.includes('timeout') || error.code === 'ECONNABORTED') && retryCount < 2) {
        console.log(`Timeout detected. Auto-retrying... (${retryCount + 1}/2)`);
        setRetryCount(retryCount + 1);
        setTimeout(() => handleConsolidate(true), 2000);
      } else {
        setConsolidationError(errorMessage);
        setError(errorMessage);
        setIsConsolidating(false);
      }
    }
  };

  return (
    <div className="file-uploader">
      <div className="grid grid-cols-3">
        {createDropzone('biometric', 'Biometric Data')}
        {createDropzone('enrollment', 'Enrollment Data')}
        {createDropzone('demographic', 'Demographic Data')}
      </div>

      {consolidationError && (
        <div className="consolidate-section">
          <div className="alert alert-error">
            <strong>Error:</strong> {consolidationError}
            <button
              className="btn btn-primary"
              onClick={() => handleConsolidate()}
              style={{ marginTop: '10px' }}
            >
              Retry Consolidation
            </button>
          </div>
        </div>
      )}

      {allUploaded && !isConsolidating && !consolidationError && (
        <div className="consolidate-section">
          <div className="alert alert-success">
            All datasets uploaded successfully! Ready to consolidate and analyze.
          </div>
          <button
            className="btn btn-primary btn-large"
            onClick={handleConsolidate}
          >
            Consolidate & Analyze Data
          </button>
        </div>
      )}
      
      {isConsolidating && (
        <div className="consolidate-section">
          <div className="alert alert-info">
            <Loader className="icon-spin" size={24} style={{ display: 'inline-block', marginRight: '10px' }} />
            <div>
              <strong>Consolidating Data{retryCount > 0 ? ` (Retry ${retryCount}/2)` : ''}...</strong>
              <p style={{ marginTop: '5px', fontSize: '14px' }}>
                Processing and merging {Object.values(uploadState).reduce((sum, state) => {
                  const match = state.message.match(/(\d+) rows/);
                  return sum + (match ? parseInt(match[1]) : 0);
                }, 0).toLocaleString()} total rows. This may take 2-5 minutes for large datasets...
              </p>
              <p style={{ marginTop: '5px', fontSize: '12px', opacity: 0.8 }}>
                Please wait... The process will automatically retry if needed.
              </p>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default FileUploader;
