import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { datasetService, authService } from '../services/api';
import { Dataset } from '../types';
import CSVUpload from './CSVUpload';
import EquipmentTypeChart from './EquipmentTypeChart';
import ParameterRangeChart from './ParameterRangeChart';

const Dashboard: React.FC = () => {
  const [currentDataset, setCurrentDataset] = useState<Dataset | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [downloading, setDownloading] = useState<boolean>(false);
  const navigate = useNavigate();

  useEffect(() => {
    if (!authService.isAuthenticated()) {
      navigate('/login');
      return;
    }

    loadLatestDataset();
  }, [navigate]);

  const loadLatestDataset = async () => {
    try {
      setLoading(true);
      const dataset = await datasetService.getLatestSummary();
      setCurrentDataset(dataset);
    } catch (error: any) {
      if (error.response?.status === 404) {
        setCurrentDataset(null);
      } else {
        console.error('Error loading dataset:', error);
      }
    } finally {
      setLoading(false);
    }
  };

  const handleUploadSuccess = (dataset: Dataset) => {
    setCurrentDataset(dataset);
  };

  const handleDownloadPDF = async () => {
    if (!currentDataset) return;

    try {
      setDownloading(true);
      const pdfBlob = await datasetService.downloadPDF(currentDataset.id);
      const url = window.URL.createObjectURL(pdfBlob);
      const link = document.createElement('a');
      link.href = url;
      link.download = `${currentDataset.file_name}_report.pdf`;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      window.URL.revokeObjectURL(url);
    } catch (error) {
      console.error('Error downloading PDF:', error);
      alert('Failed to download PDF report');
    } finally {
      setDownloading(false);
    }
  };

  const handleLogout = () => {
    authService.logout();
    navigate('/login');
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-lg">Loading...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex justify-between items-center">
            <h1 className="text-2xl font-bold text-gray-900">Chemical Equipment Visualizer</h1>
            <div className="flex space-x-4">
              <button
                onClick={() => navigate('/history')}
                className="bg-gray-600 text-white px-4 py-2 rounded-md hover:bg-gray-700"
              >
                History
              </button>
              <button
                onClick={handleLogout}
                className="bg-red-600 text-white px-4 py-2 rounded-md hover:bg-red-700"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
          <div className="lg:col-span-1">
            <CSVUpload onUploadSuccess={handleUploadSuccess} />
          </div>
          
          <div className="lg:col-span-2">
            {currentDataset ? (
              <div className="bg-white p-6 rounded-lg shadow-md">
                <div className="flex justify-between items-center mb-4">
                  <h3 className="text-lg font-semibold">Current Dataset</h3>
                  <button
                    onClick={handleDownloadPDF}
                    disabled={downloading}
                    className="bg-green-600 text-white px-4 py-2 rounded-md hover:bg-green-700 disabled:opacity-50"
                  >
                    {downloading ? 'Downloading...' : 'Download PDF Report'}
                  </button>
                </div>
                
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div className="bg-blue-50 p-4 rounded">
                    <h4 className="font-medium text-blue-900">File Name</h4>
                    <p className="text-blue-700">{currentDataset.file_name}</p>
                  </div>
                  <div className="bg-blue-50 p-4 rounded">
                    <h4 className="font-medium text-blue-900">Upload Date</h4>
                    <p className="text-blue-700">{new Date(currentDataset.uploaded_at).toLocaleDateString()}</p>
                  </div>
                  <div className="bg-green-50 p-4 rounded">
                    <h4 className="font-medium text-green-900">Total Equipment</h4>
                    <p className="text-green-700">{currentDataset.total_records}</p>
                  </div>
                  <div className="bg-green-50 p-4 rounded">
                    <h4 className="font-medium text-green-900">Avg Flowrate</h4>
                    <p className="text-green-700">{currentDataset.avg_flowrate.toFixed(2)} L/min</p>
                  </div>
                  <div className="bg-yellow-50 p-4 rounded">
                    <h4 className="font-medium text-yellow-900">Avg Pressure</h4>
                    <p className="text-yellow-700">{currentDataset.avg_pressure.toFixed(2)} bar</p>
                  </div>
                  <div className="bg-yellow-50 p-4 rounded">
                    <h4 className="font-medium text-yellow-900">Avg Temperature</h4>
                    <p className="text-yellow-700">{currentDataset.avg_temperature.toFixed(2)} °C</p>
                  </div>
                </div>
              </div>
            ) : (
              <div className="bg-white p-6 rounded-lg shadow-md">
                <h3 className="text-lg font-semibold mb-4">No Dataset Available</h3>
                <p className="text-gray-600">Please upload a CSV file to start analyzing equipment data.</p>
              </div>
            )}
          </div>
        </div>

        {currentDataset && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="bg-white p-6 rounded-lg shadow-md">
              <EquipmentTypeChart dataset={currentDataset} />
            </div>
            <div className="bg-white p-6 rounded-lg shadow-md">
              <ParameterRangeChart dataset={currentDataset} />
            </div>
          </div>
        )}
      </main>
    </div>
  );
};

export default Dashboard;