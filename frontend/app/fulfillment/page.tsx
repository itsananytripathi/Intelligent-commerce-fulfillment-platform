'use client';

import { useEffect, useState } from 'react';
import { AppLayout } from '@/components/app-layout';
import { mockETAPrediction } from '@/lib/mock-data';
import {
  ETAPredictionInput,
  ETAPredictionOutput,
} from '@/lib/types';
import { API_BASE_URL } from '@/lib/config';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { zodResolver } from '@hookform/resolvers/zod';
import { motion } from 'framer-motion';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, LineChart, Line, Legend } from 'recharts';
import { Truck, MapPin, Clock } from 'lucide-react';

// Form validation schema
const etaFormSchema = z.object({
  warehouseId: z.string().min(1, 'Warehouse ID required'),
  latitude: z.number().min(-90).max(90),
  longitude: z.number().min(-180).max(180),
  distance: z.number().min(0),
  trafficCondition: z.enum(['low', 'medium', 'high']),
  productWeight: z.number().min(0),
});

type ETAFormData = z.infer<typeof etaFormSchema>;

export default function FulfillmentPage() {
  const [result, setResult] = useState<ETAPredictionOutput | null>(null);
  const [loading, setLoading] = useState(false);
  const [submitted, setSubmitted] = useState(false);

  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm<ETAFormData>({
    resolver: zodResolver(etaFormSchema),
    defaultValues: {
      warehouseId: 'WAREHOUSE-001',
      latitude: 40.7128,
      longitude: -74.006,
      distance: 125,
      trafficCondition: 'medium',
      productWeight: 2.5,
    },
  });

  const onSubmit = async (data: ETAFormData) => {
    setLoading(true);
    setSubmitted(true);

    try {
      const response = await fetch(`${API_BASE_URL}/predict-eta`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(data),
      });
      const result = await response.json();

      // Map backend response to frontend format
      setResult({
        estimatedETA: result.eta_hours,
        bestRoute: 'Route-A (Express)',
        fulfillmentScore: result.confidence / 100,
        deliveryConfidence: result.confidence / 100,
        alternateRoutes: ['Route-B (Standard)', 'Route-C (Economy)'],
      });
    } catch (error) {
      console.error('[v0] Error fetching ETA prediction:', error);
      // Fallback to mock data on error
      setResult(mockETAPrediction);
    } finally {
      setLoading(false);
    }
  };

  const routeComparison = [
    { name: 'Route-A', time: 2.5, distance: 125, cost: 45 },
    { name: 'Route-B', time: 3.2, distance: 145, cost: 35 },
    { name: 'Route-C', time: 4.1, distance: 180, cost: 25 },
  ];

  const etaTimeline = [
    { hour: 'Now', status: 50 },
    { hour: '+30 min', status: 65 },
    { hour: '+1 hr', status: 80 },
    { hour: '+1.5 hr', status: 90 },
    { hour: '+2 hr', status: 95 },
    { hour: '+2.5 hr', status: 100 },
  ];

  const displayResult = result || mockETAPrediction;

  return (
    <AppLayout>
      <div className="space-y-8">
        {/* Header */}
        <div>
          <h1 className="text-3xl font-bold text-foreground">Fulfillment Intelligence</h1>
          <p className="text-muted-foreground mt-2">
            Optimize delivery routes and predict accurate ETAs
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Form Section */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <h2 className="text-lg font-semibold text-foreground mb-6">Route Analysis</h2>
            <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-foreground mb-2">
                  Warehouse ID
                </label>
                <input
                  {...register('warehouseId')}
                  className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground placeholder-muted-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                  placeholder="WAREHOUSE-001"
                />
                {errors.warehouseId && (
                  <p className="text-red-500 text-xs mt-1">{errors.warehouseId.message}</p>
                )}
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Latitude
                  </label>
                  <input
                    {...register('latitude', { valueAsNumber: true })}
                    type="number"
                    step="0.0001"
                    className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground placeholder-muted-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Longitude
                  </label>
                  <input
                    {...register('longitude', { valueAsNumber: true })}
                    type="number"
                    step="0.0001"
                    className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground placeholder-muted-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Distance (km)
                  </label>
                  <input
                    {...register('distance', { valueAsNumber: true })}
                    type="number"
                    className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground placeholder-muted-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Product Weight (kg)
                  </label>
                  <input
                    {...register('productWeight', { valueAsNumber: true })}
                    type="number"
                    step="0.1"
                    className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground placeholder-muted-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                  />
                </div>
              </div>

              <div>
                <label className="block text-sm font-medium text-foreground mb-2">
                  Traffic Condition
                </label>
                <select
                  {...register('trafficCondition')}
                  className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                >
                  <option value="low">Low Traffic</option>
                  <option value="medium">Medium Traffic</option>
                  <option value="high">High Traffic</option>
                </select>
              </div>

              <button
                type="submit"
                disabled={loading}
                className="w-full mt-6 px-4 py-2 bg-primary text-primary-foreground rounded-lg font-medium hover:opacity-90 transition-opacity disabled:opacity-50"
              >
                {loading ? 'Optimizing...' : 'Optimize Route'}
              </button>
            </form>
          </motion.div>

          {/* Results Section */}
          {submitted && (
            <motion.div
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              className="space-y-6"
            >
              {/* Main Stats */}
              <div className="grid grid-cols-2 gap-4">
                <div className="bg-primary/10 rounded-lg p-4 border border-primary/20">
                  <div className="flex items-center gap-2 mb-2">
                    <Clock className="w-4 h-4 text-primary" />
                    <p className="text-xs text-muted-foreground uppercase font-medium">ETA</p>
                  </div>
                  <h4 className="text-3xl font-bold text-primary">
                    {displayResult.estimatedETA.toFixed(1)}h
                  </h4>
                </div>
                <div className="bg-accent/10 rounded-lg p-4 border border-accent/20">
                  <div className="flex items-center gap-2 mb-2">
                    <Truck className="w-4 h-4 text-accent" />
                    <p className="text-xs text-muted-foreground uppercase font-medium">
                      Fulfillment Score
                    </p>
                  </div>
                  <h4 className="text-3xl font-bold text-accent">
                    {(displayResult.fulfillmentScore * 100).toFixed(0)}%
                  </h4>
                </div>
              </div>

              {/* Recommended Route */}
              <div className="bg-card border border-border rounded-lg p-4">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-xs text-muted-foreground uppercase font-medium mb-1">
                      Recommended Route
                    </p>
                    <h3 className="text-xl font-bold text-foreground">
                      {displayResult.bestRoute}
                    </h3>
                  </div>
                  <div className="text-right">
                    <p className="text-xs text-muted-foreground uppercase font-medium mb-1">
                      Confidence
                    </p>
                    <h3 className="text-2xl font-bold text-green-500">
                      {(displayResult.deliveryConfidence * 100).toFixed(1)}%
                    </h3>
                  </div>
                </div>
              </div>

              {/* Alternate Routes */}
              <div className="bg-card border border-border rounded-lg p-4">
                <p className="text-sm font-medium text-foreground mb-3">Alternative Routes</p>
                <div className="space-y-2">
                  {displayResult.alternateRoutes.map((route, idx) => (
                    <div
                      key={idx}
                      className="flex items-center justify-between px-3 py-2 bg-input border border-border rounded-lg"
                    >
                      <span className="text-sm text-muted-foreground">{route}</span>
                      <span className="text-xs text-primary font-medium">Available</span>
                    </div>
                  ))}
                </div>
              </div>
            </motion.div>
          )}
        </div>

        {/* Charts */}
        {submitted && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Route Comparison */}
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.2 }}
              className="bg-card border border-border rounded-xl p-6"
            >
              <h3 className="text-lg font-semibold text-foreground mb-4">Route Comparison</h3>
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={routeComparison}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                  <XAxis dataKey="name" stroke="#9ca3af" />
                  <YAxis stroke="#9ca3af" />
                  <Tooltip
                    contentStyle={{
                      backgroundColor: '#111530',
                      border: '1px solid #1f2937',
                      borderRadius: '8px',
                    }}
                  />
                  <Legend />
                  <Bar dataKey="time" fill="#0ea5e9" name="Time (hours)" />
                  <Bar dataKey="cost" fill="#ff6b35" name="Cost ($)" />
                </BarChart>
              </ResponsiveContainer>
            </motion.div>

            {/* ETA Timeline */}
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.3 }}
              className="bg-card border border-border rounded-xl p-6"
            >
              <h3 className="text-lg font-semibold text-foreground mb-4">Delivery Timeline</h3>
              <ResponsiveContainer width="100%" height={300}>
                <LineChart data={etaTimeline}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                  <XAxis dataKey="hour" stroke="#9ca3af" />
                  <YAxis stroke="#9ca3af" domain={[0, 100]} />
                  <Tooltip
                    contentStyle={{
                      backgroundColor: '#111530',
                      border: '1px solid #1f2937',
                      borderRadius: '8px',
                    }}
                  />
                  <Line
                    type="monotone"
                    dataKey="status"
                    stroke="#10b981"
                    strokeWidth={2}
                    dot={{ fill: '#10b981', r: 4 }}
                    name="Delivery Progress (%)"
                  />
                </LineChart>
              </ResponsiveContainer>
            </motion.div>
          </div>
        )}
      </div>
    </AppLayout>
  );
}
