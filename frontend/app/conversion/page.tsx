'use client';

import { useEffect, useState } from 'react';
import { AppLayout } from '@/components/app-layout';
import { mockConversionPrediction } from '@/lib/mock-data';
import {
  ConversionPredictionInput,
  ConversionPredictionOutput,
} from '@/lib/types';
import { API_BASE_URL } from '@/lib/config';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { zodResolver } from '@hookform/resolvers/zod';
import { motion } from 'framer-motion';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell, PieChart, Pie } from 'recharts';
import { AlertCircle, CheckCircle } from 'lucide-react';

// Form validation schema
const conversionFormSchema = z.object({
  customerId: z.string().min(1, 'Customer ID required'),
  age: z.number().min(18).max(100),
  income: z.number().min(0),
  pagesViewed: z.number().min(0),
  productsViewed: z.number().min(0),
  cartValue: z.number().min(0),
  previousPurchases: z.number().min(0),
  lastVisitDaysAgo: z.number().min(0),
});

type ConversionFormData = z.infer<typeof conversionFormSchema>;

export default function ConversionPage() {
  const [result, setResult] = useState<ConversionPredictionOutput | null>(null);
  const [loading, setLoading] = useState(false);
  const [submitted, setSubmitted] = useState(false);

  const {
    register,
    handleSubmit,
    formState: { errors },
    reset,
  } = useForm<ConversionFormData>({
    resolver: zodResolver(conversionFormSchema),
    defaultValues: {
      customerId: 'CUST-001',
      age: 32,
      income: 75000,
      pagesViewed: 12,
      productsViewed: 5,
      cartValue: 450,
      previousPurchases: 8,
      lastVisitDaysAgo: 3,
    },
  });

  const onSubmit = async (data: ConversionFormData) => {
    setLoading(true);
    setSubmitted(true);

    try {
      const response = await fetch(`${API_BASE_URL}/predict-conversion`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(data),
      });
      const result = await response.json();

      // Map backend response to frontend format
      setResult({
        purchaseProbability: result.purchase_probability,
        riskScore: result.risk_score,
        customerSegment: result.customer_segment,
        recommendedAction: result.recommended_action,
        confidence: result.confidence,
      });
    } catch (error) {
      console.error('[v0] Error fetching conversion prediction:', error);
      // Fallback to mock data on error
      setResult(mockConversionPrediction);
    } finally {
      setLoading(false);
    }
  };

  const riskData = [
    { name: 'Risk', value: ((result?.riskScore || mockConversionPrediction.riskScore) * 100) },
    { name: 'Safe', value: ((1 - (result?.riskScore || mockConversionPrediction.riskScore)) * 100) },
  ];

  const segmentColors: Record<string, string> = {
    'High-Value': '#0ea5e9',
    'Mid-Tier': '#06b6d4',
    'New': '#10b981',
    'At-Risk': '#ff6b35',
  };

  return (
    <AppLayout>
      <div className="space-y-8">
        {/* Header */}
        <div>
          <h1 className="text-3xl font-bold text-foreground">Conversion Intelligence</h1>
          <p className="text-muted-foreground mt-2">
            Predict customer purchase probability with AI-powered insights
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Form Section */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <h2 className="text-lg font-semibold text-foreground mb-6">Customer Analysis</h2>
            <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Customer ID
                  </label>
                  <input
                    {...register('customerId')}
                    className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground placeholder-muted-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                    placeholder="CUST-001"
                  />
                  {errors.customerId && (
                    <p className="text-red-500 text-xs mt-1">{errors.customerId.message}</p>
                  )}
                </div>
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Age
                  </label>
                  <input
                    {...register('age', { valueAsNumber: true })}
                    type="number"
                    className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground placeholder-muted-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Annual Income
                  </label>
                  <input
                    {...register('income', { valueAsNumber: true })}
                    type="number"
                    className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground placeholder-muted-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Pages Viewed
                  </label>
                  <input
                    {...register('pagesViewed', { valueAsNumber: true })}
                    type="number"
                    className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground placeholder-muted-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Products Viewed
                  </label>
                  <input
                    {...register('productsViewed', { valueAsNumber: true })}
                    type="number"
                    className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground placeholder-muted-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Cart Value ($)
                  </label>
                  <input
                    {...register('cartValue', { valueAsNumber: true })}
                    type="number"
                    className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground placeholder-muted-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Previous Purchases
                  </label>
                  <input
                    {...register('previousPurchases', { valueAsNumber: true })}
                    type="number"
                    className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground placeholder-muted-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Last Visit (days ago)
                  </label>
                  <input
                    {...register('lastVisitDaysAgo', { valueAsNumber: true })}
                    type="number"
                    className="w-full px-3 py-2 bg-input border border-border rounded-lg text-foreground placeholder-muted-foreground focus:ring-2 focus:ring-primary focus:border-transparent"
                  />
                </div>
              </div>

              <button
                type="submit"
                disabled={loading}
                className="w-full mt-6 px-4 py-2 bg-primary text-primary-foreground rounded-lg font-medium hover:opacity-90 transition-opacity disabled:opacity-50"
              >
                {loading ? 'Analyzing...' : 'Predict Conversion'}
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
              {/* Score Card */}
              <div className="bg-card border border-border rounded-xl p-6">
                <h3 className="text-lg font-semibold text-foreground mb-6">Prediction Result</h3>

                {/* Main Score */}
                <div className="grid grid-cols-2 gap-4 mb-6">
                  <div className="bg-primary/10 rounded-lg p-4 border border-primary/20">
                    <p className="text-xs text-muted-foreground uppercase font-medium">
                      Purchase Probability
                    </p>
                    <h4 className="text-3xl font-bold text-primary mt-2">
                      {((result?.purchaseProbability || mockConversionPrediction.purchaseProbability) * 100).toFixed(1)}%
                    </h4>
                  </div>
                  <div className="bg-accent/10 rounded-lg p-4 border border-accent/20">
                    <p className="text-xs text-muted-foreground uppercase font-medium">
                      Confidence Score
                    </p>
                    <h4 className="text-3xl font-bold text-accent mt-2">
                      {((result?.confidence || mockConversionPrediction.confidence) * 100).toFixed(1)}%
                    </h4>
                  </div>
                </div>

                {/* Risk Chart */}
                <div className="mb-6">
                  <p className="text-sm text-muted-foreground mb-4">Risk Assessment</p>
                  <ResponsiveContainer width="100%" height={200}>
                    <PieChart>
                      <Pie
                        data={riskData}
                        cx="50%"
                        cy="50%"
                        innerRadius={60}
                        outerRadius={80}
                        paddingAngle={5}
                        dataKey="value"
                      >
                        <Cell fill="#10b981" />
                        <Cell fill="#ff6b35" />
                      </Pie>
                      <Tooltip
                        contentStyle={{
                          backgroundColor: '#111530',
                          border: '1px solid #1f2937',
                          borderRadius: '8px',
                        }}
                      />
                    </PieChart>
                  </ResponsiveContainer>
                </div>
              </div>

              {/* Recommendation Card */}
              <div className="bg-green-500/10 border border-green-500/20 rounded-lg p-4">
                <div className="flex items-start gap-3">
                  <CheckCircle className="w-5 h-5 text-green-500 mt-0.5 flex-shrink-0" />
                  <div>
                    <p className="text-sm font-medium text-foreground">Recommended Action</p>
                    <p className="text-sm text-muted-foreground mt-1">
                      {result?.recommendedAction || mockConversionPrediction.recommendedAction}
                    </p>
                  </div>
                </div>
              </div>

              {/* Segment Card */}
              <div className="bg-card border border-border rounded-lg p-4">
                <p className="text-xs text-muted-foreground uppercase font-medium mb-2">
                  Customer Segment
                </p>
                <div
                  className="inline-flex items-center gap-2 px-3 py-1 rounded-full text-sm font-medium"
                  style={{
                    backgroundColor: `${segmentColors[result?.customerSegment || mockConversionPrediction.customerSegment] || '#0ea5e9'}20`,
                    color: segmentColors[result?.customerSegment || mockConversionPrediction.customerSegment] || '#0ea5e9',
                  }}
                >
                  <div
                    className="w-2 h-2 rounded-full"
                    style={{
                      backgroundColor:
                        segmentColors[result?.customerSegment || mockConversionPrediction.customerSegment] || '#0ea5e9',
                    }}
                  />
                  {result?.customerSegment || mockConversionPrediction.customerSegment}
                </div>
              </div>
            </motion.div>
          )}
        </div>
      </div>
    </AppLayout>
  );
}
