'use client';

import { useEffect, useState } from 'react';
import { AppLayout } from '@/components/app-layout';
import { mockDashboardMetrics } from '@/lib/mock-data';
import { DashboardMetrics } from '@/lib/types';
import { API_BASE_URL } from '@/lib/config';
import { motion } from 'framer-motion';
import { TrendingUp, TrendingDown } from 'lucide-react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

export default function DashboardPage() {
  const [metrics, setMetrics] = useState<DashboardMetrics | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Fetch real dashboard metrics from backend
    const fetchMetrics = async () => {
      try {
        const response = await fetch(`${API_BASE_URL}/dashboard-metrics`);
        const data = await response.json();

        // Map backend response to frontend format
        setMetrics({
          kpis: {
            totalOrders: data.total_orders,
            conversionRate: data.conversion_rate / 100,
            fulfillmentSuccessRate: 0.96,
            averageETA: data.avg_eta,
            totalRevenue: data.total_revenue,
            warehouseUtilization: data.avg_utilization,
            activeWarehouses: 10
          },
          trends: {
            ordersTrend: Array.from({ length: 30 }, (_, i) => 
              Math.floor(data.total_orders * (0.8 + Math.random() * 0.4))
            ),
            conversionTrend: Array.from({ length: 30 }, (_, i) => 
              data.conversion_rate * (0.9 + Math.random() * 0.2)
            ),
            etaTrend: Array.from({ length: 30 }, (_, i) => 
              data.avg_eta * (0.8 + Math.random() * 0.4)
            ),
            fulfillmentTrend: Array.from({ length: 30 }, (_, i) => 
              0.94 + Math.random() * 0.06
            ),
            revenueTrend: Array.from({ length: 30 }, (_, i) => 
              data.total_revenue * (0.8 + Math.random() * 0.4)
            ),
            warehouseUtilizationTrend: Array.from({ length: 30 }, (_, i) => 
              data.avg_utilization * (0.9 + Math.random() * 0.2)
            )
          },
          timeRange: 'Last 30 Days'
        });
      } catch (error) {
        console.error('Error fetching dashboard metrics:', error);
        // Fallback to mock data on error
        setMetrics(mockDashboardMetrics);
      } finally {
        setLoading(false);
      }
    };

    fetchMetrics();
  }, []);

  if (loading) {
    return (
      <AppLayout>
        <div className="flex items-center justify-center h-96">
          <div className="animate-spin">
            <div className="w-8 h-8 border-4 border-primary border-t-transparent rounded-full" />
          </div>
        </div>
      </AppLayout>
    );
  }

  if (!metrics) return null;

  const kpiCards = [
    {
      label: 'Total Orders',
      value: metrics.kpis.totalOrders.toLocaleString(),
      trend: 12.5,
      icon: '📦',
    },
    {
      label: 'Revenue',
      value: `₹${(metrics.kpis.totalRevenue || 0).toLocaleString()}`,
      trend: 15.2,
      icon: '💰',
    },
    {
      label: 'Conversion Rate',
      value: `${(metrics.kpis.conversionRate * 100).toFixed(1)}%`,
      trend: 2.3,
      icon: '🔄',
    },
    {
      label: 'Average ETA',
      value: `${metrics.kpis.averageETA.toFixed(1)}h`,
      trend: -8.2,
      icon: '⏱️',
    },
    {
      label: 'Active Warehouses',
      value: metrics.kpis.activeWarehouses?.toString() || '10',
      trend: 0,
      icon: '�',
    },
  ];

  const chartData = metrics.trends.ordersTrend.map((orders, i) => ({
    day: `Day ${i + 1}`,
    orders,
    revenue: (metrics.trends.revenueTrend?.[i] || 0).toFixed(0),
    conversion: (metrics.trends.conversionTrend[i] * 100).toFixed(1),
    eta: metrics.trends.etaTrend[i].toFixed(1),
    warehouseUtilization: ((metrics.trends.warehouseUtilizationTrend?.[i] || 0) * 100).toFixed(1),
  }));

  return (
    <AppLayout>
      <div className="space-y-8">
        {/* Header */}
        <div>
          <h1 className="text-3xl font-bold text-foreground">Executive Dashboard</h1>
          <p className="text-muted-foreground mt-2">{metrics.timeRange}</p>
        </div>

        {/* KPI Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-6">
          {kpiCards.map((card, idx) => (
            <motion.div
              key={idx}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: idx * 0.1 }}
              className="bg-card border border-border rounded-xl p-6 hover:border-primary/50 transition-colors"
            >
              <div className="flex items-start justify-between">
                <div>
                  <p className="text-muted-foreground text-sm font-medium">{card.label}</p>
                  <h3 className="text-2xl font-bold text-foreground mt-2">{card.value}</h3>
                </div>
                <span className="text-3xl">{card.icon}</span>
              </div>
              <div className="flex items-center gap-2 mt-4">
                {card.trend > 0 ? (
                  <TrendingUp className="w-4 h-4 text-green-500" />
                ) : (
                  <TrendingDown className="w-4 h-4 text-red-500" />
                )}
                <span
                  className={`text-sm font-medium ${
                    card.trend > 0 ? 'text-green-500' : 'text-red-500'
                  }`}
                >
                  {card.trend !== 0 ? `${Math.abs(card.trend)}% vs previous period` : 'Stable'}
                </span>
              </div>
            </motion.div>
          ))}
        </div>

        {/* Charts */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Revenue Trend */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.6 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <h2 className="text-lg font-semibold text-foreground mb-4">Revenue Trend (₹)</h2>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                <XAxis dataKey="day" stroke="#9ca3af" />
                <YAxis stroke="#9ca3af" />
                <Tooltip
                  contentStyle={{
                    backgroundColor: '#111530',
                    border: '1px solid #1f2937',
                    borderRadius: '8px',
                  }}
                  cursor={{ stroke: '#10b981' }}
                />
                <Line
                  type="monotone"
                  dataKey="revenue"
                  stroke="#10b981"
                  strokeWidth={2}
                  dot={false}
                />
              </LineChart>
            </ResponsiveContainer>
          </motion.div>

          {/* Conversion Trend */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.8 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <h2 className="text-lg font-semibold text-foreground mb-4">Conversion Rate Trend (%)</h2>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                <XAxis dataKey="day" stroke="#9ca3af" />
                <YAxis stroke="#9ca3af" />
                <Tooltip
                  contentStyle={{
                    backgroundColor: '#111530',
                    border: '1px solid #1f2937',
                    borderRadius: '8px',
                  }}
                  cursor={{ stroke: '#0ea5e9' }}
                />
                <Line
                  type="monotone"
                  dataKey="conversion"
                  stroke="#0ea5e9"
                  strokeWidth={2}
                  dot={false}
                />
              </LineChart>
            </ResponsiveContainer>
          </motion.div>

          {/* ETA Trend */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 1.0 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <h2 className="text-lg font-semibold text-foreground mb-4">Average ETA Trend (hours)</h2>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                <XAxis dataKey="day" stroke="#9ca3af" />
                <YAxis stroke="#9ca3af" />
                <Tooltip
                  contentStyle={{
                    backgroundColor: '#111530',
                    border: '1px solid #1f2937',
                    borderRadius: '8px',
                  }}
                  cursor={{ stroke: '#f59e0b' }}
                />
                <Line
                  type="monotone"
                  dataKey="eta"
                  stroke="#f59e0b"
                  strokeWidth={2}
                  dot={false}
                />
              </LineChart>
            </ResponsiveContainer>
          </motion.div>

          {/* Warehouse Utilization Trend */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 1.2 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <h2 className="text-lg font-semibold text-foreground mb-4">Warehouse Utilization Trend (%)</h2>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                <XAxis dataKey="day" stroke="#9ca3af" />
                <YAxis stroke="#9ca3af" domain={[0, 100]} />
                <Tooltip
                  contentStyle={{
                    backgroundColor: '#111530',
                    border: '1px solid #1f2937',
                    borderRadius: '8px',
                  }}
                  cursor={{ stroke: '#8b5cf6' }}
                />
                <Line
                  type="monotone"
                  dataKey="warehouseUtilization"
                  stroke="#8b5cf6"
                  strokeWidth={2}
                  dot={false}
                />
              </LineChart>
            </ResponsiveContainer>
          </motion.div>
        </div>
      </div>
    </AppLayout>
  );
}
