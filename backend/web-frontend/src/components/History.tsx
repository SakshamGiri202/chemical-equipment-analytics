import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { datasetService, authService } from '../services/api';
import { Dataset } from '../types';

const History: React.FC = () => {
  const [datasets, setDatasets] = useState<Dataset[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string>('');
  const [downloading, setDownloading] = useState<{ [key: number]: boolean }>({});
  const navigate = useNavigate();

  useEffect(() => {
    if (!authService.isAuthenticated()) {
      navigate('/login');
      return;
    }

    loadHistory();
  }, [navigate]);

  const loadHistory = async () => {
    try {
      setLoading(true);
      const history = await datasetService.getHistory();
      setDatasets(history);
    } catch (error: any) {
      setError('Failed to load history');
    } finally {
      setLoading(false);
    }
  };

  const handleDownloadPDF = async (dataset: Dataset) => {
    try {
      setDownloading(prev => ({ ...prev, [dataset.id]: true }));
      const pdfBlob = await datasetService.downloadPDF(dataset.id);
      const url = window.URL.createObjectURL(pdfBlob);
      const link = document.createElement('a');
      link.href = url;
      link.download = `${dataset.file_name}_report.pdf`;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      window.URL.revokeObjectURL(url);
    } catch (error) {
      console.error('Error downloading PDF:', error);
      alert('Failed to download PDF report');
    } finally {
      setDownloading(prev => ({ ...prev, [dataset.id]: false }));
    }
  };

  const handleViewDashboard = () => {
    navigate('/dashboard');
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
            <h1 className="text-2xl font-bold text-gray-900">Dataset History</h1>
            <div className="flex space-x-4">
              <button
                onClick={handleViewDashboard}
                className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700"
              >
                Dashboard
              </button>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {error && (
          <div className="mb-6 bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
            {error}
          </div>
        )}

        {datasets.length === 0 ? (
          <div className="bg-white p-6 rounded-lg shadow-md text-center">
            <h3 className="text-lg font-semibold mb-2">No Datasets Found</h3>
            <p className="text-gray-600">Upload some CSV files to see them here.</p>
            <button
              onClick={handleViewDashboard}
              className="mt-4 bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700"
            >
              Upload Dataset
            </button>
          </div>
        ) : (
          <div className="bg-white shadow overflow-hidden sm:rounded-md">
            <ul className="divide-y divide-gray-200">
              {datasets.map((dataset) => (
                <li key={dataset.id}>
                  <div className="px-4 py-4 sm:px-6">
                    <div className="flex items-center justify-between">
                      <div className="flex-1">
                        <div className="flex items-center justify-between">
                          <p className="text-sm font-medium text-blue-600 truncate">
                            {dataset.file_name}
                          </p>
                          <div className="ml-2 flex-shrink-0 flex">
                            <p className="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-green-100 text-green-800">
                              {dataset.total_records} records
                            </p>
                          </div>
                        </div>
                        <div className="mt-2 sm:flex sm:justify-between">
                          <div className="sm:flex">
                            <p className="flex items-center text-sm text-gray-500">
                              Uploaded: {new Date(dataset.uploaded_at).toLocaleDateString()}
                            </p>
                          </div>
                          <div className="mt-2 flex items-center text-xs text-gray-500 sm:mt-0 space-x-2">
                            <span>Avg: {dataset.avg_flowrate.toFixed(1)} L/min</span>
                            <span>•</span>
                            <span>{dataset.avg_pressure.toFixed(1)} bar</span>
                            <span>•</span>
                            <span>{dataset.avg_temperature.toFixed(1)} °C</span>
                          </div>
                        </div>
                        
                        <div className="mt-3 grid grid-cols-1 sm:grid-cols-3 gap-4">
                          <div className="text-sm text-gray-600">
                            <span className="font-medium">Flowrate:</span> {dataset.min_flowrate} - {dataset.max_flowrate} L/min
                          </div>
                          <div className="text-sm text-gray-600">
                            <span className="font-medium">Pressure:</span> {dataset.min_pressure.toFixed(1)} - {dataset.max_pressure.toFixed(1)} bar
                          </div>
                          <div className="text-sm text-gray-600">
                            <span className="font-medium">Temperature:</span> {dataset.min_temperature} - {dataset.max_temperature} °C
                          </div>
                        </div>

                        <div className="mt-3">
                          <div className="text-sm text-gray-600">
                            <span className="font-medium">Equipment Types:</span>
                            <div className="mt-1 flex flex-wrap gap-2">
                              {Object.entries(dataset.equipment_type_distribution).map(([type, count]) => (
                                <span key={type} className="px-2 py-1 text-xs bg-gray-100 rounded">
                                  {type}: {count}
                                </span>
                              ))}
                            </div>
                          </div>
                        </div>
                      </div>
                      <div className="ml-4 flex-shrink-0">
                        <button
                          onClick={() => handleDownloadPDF(dataset)}
                          disabled={downloading[dataset.id]}
                          className="bg-green-600 text-white px-4 py-2 rounded-md hover:bg-green-700 disabled:opacity-50 text-sm"
                        >
                          {downloading[dataset.id] ? 'Downloading...' : 'Download PDF'}
                        </button>
                      </div>
                    </div>
                  </div>
                </li>
              ))}
            </ul>
          </div>
        )}
      </main>
    </div>
  );
};

export default History;