'use client';

import { useEffect, useState } from 'react';
import axios from 'axios';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { BarChart, Bar, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

export default function Analysis() {
  const [loading, setLoading] = useState(true);
  const [analysisData, setAnalysisData] = useState<any>(null);

  useEffect(() => {
    const fetchAnalysis = async () => {
      try {
        const response = await axios.get('/api/analysis');
        setAnalysisData(response.data.data);
      } catch (error) {
        console.error('Error fetching analysis:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchAnalysis();
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
          <p className="text-slate-600">Loading analysis...</p>
        </div>
      </div>
    );
  }

  const modelData = analysisData?.models ? Object.entries(analysisData.models).map(([name, data]: [string, any]) => ({
    name: name.replace(/_/g, ' ').toUpperCase(),
    RMSE: data.rmse,
    MAE: data.mae,
    R2: (data.r2 * 100).toFixed(1)
  })) : [];

  const insightCards = analysisData?.insights || [];
  const summary = analysisData?.summary || {};

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 p-8">
      <div className="max-w-7xl mx-auto">
        <div className="mb-12">
          <h1 className="text-4xl font-bold text-slate-900 mb-2">Analysis & Insights</h1>
          <p className="text-slate-600">Comprehensive ML model performance and market insights</p>
        </div>

        {/* Summary Statistics */}
        <div className="grid md:grid-cols-4 gap-4 mb-8">
          <Card className="shadow-md">
            <CardContent className="pt-6">
              <p className="text-sm text-slate-600 mb-2">Total Records</p>
              <p className="text-3xl font-bold text-slate-900">{summary.total_records?.toLocaleString()}</p>
            </CardContent>
          </Card>
          <Card className="shadow-md">
            <CardContent className="pt-6">
              <p className="text-sm text-slate-600 mb-2">Average Price</p>
              <p className="text-3xl font-bold text-slate-900">${summary.avg_price?.toFixed(2)}</p>
            </CardContent>
          </Card>
          <Card className="shadow-md">
            <CardContent className="pt-6">
              <p className="text-sm text-slate-600 mb-2">Price Range</p>
              <p className="text-3xl font-bold text-slate-900">${summary.min_price} - ${summary.max_price}</p>
            </CardContent>
          </Card>
          <Card className="shadow-md">
            <CardContent className="pt-6">
              <p className="text-sm text-slate-600 mb-2">Categories</p>
              <p className="text-3xl font-bold text-slate-900">{summary.categories}</p>
            </CardContent>
          </Card>
        </div>

        {/* Model Performance Chart */}
        <Card className="shadow-lg mb-8">
          <CardHeader>
            <CardTitle>ML Model Performance Comparison</CardTitle>
            <CardDescription>RMSE (lower is better) and R² Score (higher is better)</CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={modelData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" angle={-45} textAnchor="end" height={80} />
                <YAxis yAxisId="left" />
                <YAxis yAxisId="right" orientation="right" />
                <Tooltip />
                <Legend />
                <Bar yAxisId="left" dataKey="RMSE" fill="#ef4444" name="RMSE (Error)" />
                <Bar yAxisId="right" dataKey="R2" fill="#22c55e" name="R² Score (%)" />
              </BarChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        {/* Key Insights */}
        <div className="mb-8">
          <h2 className="text-2xl font-bold text-slate-900 mb-6">Key Business Insights</h2>
          <div className="grid md:grid-cols-2 gap-6">
            {insightCards.map((insight: any, idx: number) => (
              <Card key={idx} className="shadow-md hover:shadow-lg transition-shadow">
                <CardHeader className="pb-3">
                  <div className="flex items-start justify-between">
                    <CardTitle className="text-lg">{insight.title}</CardTitle>
                    <span className={`px-3 py-1 rounded-full text-xs font-semibold ${
                      insight.impact === 'High' ? 'bg-red-100 text-red-700' :
                      insight.impact === 'Medium' ? 'bg-yellow-100 text-yellow-700' :
                      'bg-blue-100 text-blue-700'
                    }`}>
                      {insight.impact} Impact
                    </span>
                  </div>
                </CardHeader>
                <CardContent>
                  <p className="text-slate-600 text-sm">{insight.description}</p>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>

        {/* Model Metrics Table */}
        <Card className="shadow-lg">
          <CardHeader>
            <CardTitle>Detailed Model Metrics</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b">
                    <th className="text-left py-3 px-4 font-semibold text-slate-700">Model</th>
                    <th className="text-right py-3 px-4 font-semibold text-slate-700">RMSE</th>
                    <th className="text-right py-3 px-4 font-semibold text-slate-700">MAE</th>
                    <th className="text-right py-3 px-4 font-semibold text-slate-700">R² Score</th>
                  </tr>
                </thead>
                <tbody>
                  {modelData.map((model: any, idx: number) => (
                    <tr key={idx} className="border-b hover:bg-slate-50">
                      <td className="py-3 px-4 font-medium text-slate-900">{model.name}</td>
                      <td className="text-right py-3 px-4 text-slate-600">{model.RMSE.toFixed(2)}</td>
                      <td className="text-right py-3 px-4 text-slate-600">{model.MAE?.toFixed(2) || '-'}</td>
                      <td className="text-right py-3 px-4 font-semibold text-blue-600">{model.R2}%</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
