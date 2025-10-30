'use client';

import { useState, useCallback } from 'react';
import { Upload, FileSpreadsheet, FileJson } from 'lucide-react';
import FileUpload from '@/components/ui/FileUpload';
import DataVisualization from '@/components/ui/DataVisualization';

export default function DataInsight() {
  const [uploadedData, setUploadedData] = useState<any>(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  const handleFileUpload = useCallback(async (file: File) => {
    setIsAnalyzing(true);
    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/api/analyze-data`, {
        method: 'POST',
        body: formData,
      });
      const data = await response.json();
      setUploadedData(data);
    } catch (error) {
      console.error('Error analyzing data:', error);
    } finally {
      setIsAnalyzing(false);
    }
  }, []);

  return (
    <div className="space-y-6">
      <div className="glass p-6 rounded-2xl">
        <h2 className="text-2xl font-bold text-white mb-2">Data Insight Analyzer</h2>
        <p className="text-gray-400 mb-6">
          Upload CSV or JSON files for automatic analysis, visualization, and insights
        </p>

        <FileUpload onUpload={handleFileUpload} isLoading={isAnalyzing} />
      </div>

      {uploadedData && (
        <div className="glass p-6 rounded-2xl">
          <h3 className="text-xl font-bold text-white mb-4">Analysis Results</h3>
          <DataVisualization data={uploadedData} />
        </div>
      )}

      {!uploadedData && !isAnalyzing && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="glass-dark p-6 rounded-xl">
            <FileSpreadsheet className="w-12 h-12 text-blue-400 mb-4" />
            <h3 className="text-lg font-semibold text-white mb-2">CSV Analysis</h3>
            <p className="text-gray-400 text-sm">
              Upload CSV files to get automatic statistical analysis, correlation matrices, and interactive charts
            </p>
          </div>
          <div className="glass-dark p-6 rounded-xl">
            <FileJson className="w-12 h-12 text-purple-400 mb-4" />
            <h3 className="text-lg font-semibold text-white mb-2">JSON Processing</h3>
            <p className="text-gray-400 text-sm">
              Analyze JSON data structures with automatic schema detection and data insights
            </p>
          </div>
        </div>
      )}
    </div>
  );
}
