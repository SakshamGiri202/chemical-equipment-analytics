import React from 'react';
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend } from 'chart.js';
import { Bar } from 'react-chartjs-2';
import { Dataset } from '../types';

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

interface ParameterRangeChartProps {
  dataset: Dataset;
}

const ParameterRangeChart: React.FC<ParameterRangeChartProps> = ({ dataset }) => {
  const data = {
    labels: ['Flowrate (L/min)', 'Pressure (bar)', 'Temperature (°C)'],
    datasets: [
      {
        label: 'Minimum',
        data: [dataset.min_flowrate, dataset.min_pressure, dataset.min_temperature],
        backgroundColor: 'rgba(54, 162, 235, 0.8)',
        borderColor: 'rgba(54, 162, 235, 1)',
        borderWidth: 1,
      },
      {
        label: 'Maximum',
        data: [dataset.max_flowrate, dataset.max_pressure, dataset.max_temperature],
        backgroundColor: 'rgba(255, 99, 132, 0.8)',
        borderColor: 'rgba(255, 99, 132, 1)',
        borderWidth: 1,
      },
      {
        label: 'Average',
        data: [dataset.avg_flowrate, dataset.avg_pressure, dataset.avg_temperature],
        backgroundColor: 'rgba(75, 192, 192, 0.8)',
        borderColor: 'rgba(75, 192, 192, 1)',
        borderWidth: 1,
      },
    ],
  };

  const options = {
    responsive: true,
    plugins: {
      legend: {
        position: 'top' as const,
      },
      title: {
        display: true,
        text: 'Parameter Ranges and Averages',
      },
    },
  };

  return <Bar data={data} options={options} />;
};

export default ParameterRangeChart;