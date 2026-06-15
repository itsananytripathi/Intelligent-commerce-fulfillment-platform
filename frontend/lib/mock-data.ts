import {
  ConversionPredictionOutput,
  ETAPredictionOutput,
  WarehouseNetwork,
  DashboardMetrics,
} from './types';

// Mock Conversion Prediction Response
export const mockConversionPrediction: ConversionPredictionOutput = {
  purchaseProbability: 0.78,
  riskScore: 0.22,
  customerSegment: 'High-Value',
  recommendedAction: 'Send personalized offer',
  confidence: 0.92,
};

// Mock ETA Prediction Response
export const mockETAPrediction: ETAPredictionOutput = {
  estimatedETA: 2.5,
  bestRoute: 'Route-A (Express)',
  fulfillmentScore: 0.89,
  deliveryConfidence: 0.95,
  alternateRoutes: ['Route-B (Standard)', 'Route-C (Economy)'],
};

// Mock Warehouse Network
export const mockWarehouseNetwork: WarehouseNetwork = {
  nodes: [
    {
      id: 'warehouse-1',
      type: 'warehouse',
      name: 'Central Warehouse',
      location: { latitude: 40.7128, longitude: -74.006 },
      capacity: 50000,
      utilization: 0.72,
      throughput: 850,
    },
    {
      id: 'warehouse-2',
      type: 'warehouse',
      name: 'West Coast Warehouse',
      location: { latitude: 37.7749, longitude: -122.4194 },
      capacity: 40000,
      utilization: 0.65,
      throughput: 620,
    },
    {
      id: 'hub-1',
      type: 'hub',
      name: 'Regional Hub A',
      location: { latitude: 41.8781, longitude: -87.6298 },
      capacity: 15000,
      utilization: 0.58,
      throughput: 280,
    },
    {
      id: 'hub-2',
      type: 'hub',
      name: 'Regional Hub B',
      location: { latitude: 33.749, longitude: -84.388 },
      capacity: 12000,
      utilization: 0.71,
      throughput: 240,
    },
    {
      id: 'customer-zone-1',
      type: 'customer',
      name: 'Northeast Territory',
      location: { latitude: 42.3601, longitude: -71.0589 },
    },
    {
      id: 'customer-zone-2',
      type: 'customer',
      name: 'Southeast Territory',
      location: { latitude: 35.0752, longitude: -78.8784 },
    },
    {
      id: 'customer-zone-3',
      type: 'customer',
      name: 'West Territory',
      location: { latitude: 39.7392, longitude: -104.9903 },
    },
  ],
  edges: [
    {
      id: 'route-1',
      source: 'warehouse-1',
      target: 'hub-1',
      distance: 450,
      estimatedTime: 6,
      status: 'active',
    },
    {
      id: 'route-2',
      source: 'warehouse-1',
      target: 'hub-2',
      distance: 650,
      estimatedTime: 9,
      status: 'active',
    },
    {
      id: 'route-3',
      source: 'warehouse-2',
      target: 'hub-1',
      distance: 1800,
      estimatedTime: 24,
      status: 'active',
    },
    {
      id: 'route-4',
      source: 'hub-1',
      target: 'customer-zone-1',
      distance: 250,
      estimatedTime: 4,
      status: 'active',
    },
    {
      id: 'route-5',
      source: 'hub-2',
      target: 'customer-zone-2',
      distance: 320,
      estimatedTime: 5,
      status: 'active',
    },
    {
      id: 'route-6',
      source: 'warehouse-2',
      target: 'customer-zone-3',
      distance: 900,
      estimatedTime: 12,
      status: 'optimized',
    },
  ],
  metrics: {
    totalActiveRoutes: 6,
    averageDeliveryDistance: 527,
    routeEfficiencyScore: 0.87,
    peakCapacityUtilization: 0.72,
    networkFulfillmentRate: 0.94,
    averageHubProcessingTime: 4.2,
    inventoryInTransit: 12500,
    nextDayDeliveryCoverage: 0.89,
  },
};

// Mock Dashboard Metrics
export const mockDashboardMetrics: DashboardMetrics = {
  kpis: {
    totalOrders: 12450,
    conversionRate: 3.24,
    averageETA: 2.8,
    fulfillmentSuccessRate: 0.96,
    warehouseUtilization: 0.68,
    networkEfficiency: 0.87,
  },
  trends: {
    ordersTrend: [8500, 8920, 9200, 9850, 10200, 10800, 11200, 12450],
    conversionTrend: [2.8, 2.95, 3.05, 3.15, 3.2, 3.22, 3.23, 3.24],
    etaTrend: [3.2, 3.1, 3.0, 2.95, 2.9, 2.85, 2.82, 2.8],
    fulfillmentTrend: [0.92, 0.93, 0.94, 0.945, 0.948, 0.95, 0.955, 0.96],
  },
  timeRange: 'Last 30 days',
};
