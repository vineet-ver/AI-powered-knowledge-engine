'use client';

import dynamic from 'next/dynamic';
import { useMemo } from 'react';

const Plot = dynamic(() => import('react-plotly.js'), { ssr: false });

interface DataVisualizationProps {
  data: any;
}

export default function DataVisualization({ data }: DataVisualizationProps) {
  const plotData = useMemo(() => {
    if (!data || !data.charts) return [];
    return data.charts;
  }, [data]);

  return (
    <div className="space-y-6">
      {data?.summary && (
        <div className="glass-dark p-4 rounded-xl">
          <h4 className="text-white font-medium mb-2">Data Summary</h4>
          <pre className="text-sm text-gray-300 whitespace-pre-wrap">{JSON.stringify(data.summary, null, 2)}</pre>
        </div>
      )}

      {plotData.length > 0 && (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {plotData.map((chart: any, index: number) => (
            <div key={index} className="glass-dark p-4 rounded-xl">
              <Plot
                data={chart.data}
                layout={{
                  ...chart.layout,
                  paper_bgcolor: 'rgba(0,0,0,0)',
                  plot_bgcolor: 'rgba(0,0,0,0)',
                  font: { color: '#fff' },
                }}
                config={{ responsive: true }}
                style={{ width: '100%', height: '400px' }}
              />
            </div>
          ))}
        </div>
      )}

      {data?.insights && (
        <div className="glass-dark p-4 rounded-xl">
          <h4 className="text-white font-medium mb-2">AI Insights</h4>
          <ul className="list-disc list-inside text-gray-300 space-y-1">
            {data.insights.map((insight: string, index: number) => (
              <li key={index}>{insight}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}
