import { useState } from 'react'
import { AppProvider } from './context/AppContext'
import Header from './components/Header'
import FileUploader from './components/FileUploader'
import Dashboard from './components/Dashboard'
import './App.css'

function App() {
  const [step, setStep] = useState<'upload' | 'dashboard'>('upload')

  const handleConsolidationComplete = () => {
    console.log('Consolidation complete, navigating to dashboard...');
    setStep('dashboard');
  };

  return (
    <AppProvider>
      <div className="app">
        <Header />
        
        <main className="main-content">
          {step === 'upload' ? (
            <div className="container">
              <div className="upload-section">
                <div className="section-header">
                  <h1>Aadhaar Data Analytics Dashboard</h1>
                  <p>Upload your three datasets (Biometric, Enrollment, and Demographic) to begin analysis</p>
                </div>
                <FileUploader onComplete={handleConsolidationComplete} />
              </div>
            </div>
          ) : (
            <Dashboard onBackToUpload={() => setStep('upload')} />
          )}
        </main>
      </div>
    </AppProvider>
  )
}

export default App
