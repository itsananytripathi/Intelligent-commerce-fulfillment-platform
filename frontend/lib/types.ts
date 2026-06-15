// Types for the ICFP platform

// Order & Conversion Types
export interface ConversionPredictionInput {
  customerId: string;
  age: number;
  income: number;
  pagesViewed: number;
  productsViewed: number;
  cartValue: number;
  previousPurchases: number;
  lastVisitDaysAgo: number;
}

export interface ConversionPredictionOutput {
  purchaseProbability: number;
  riskScore: number;
  customerSegment: string;
  recommendedAction: string;
  confidence: number;
}

// ETA & Fulfillment Types
export interface ETAPredictionInput {
  warehouseId: string;
  customerLocation: {
    latitude: number;
    longitude: number;
  };
  distance: number;
  trafficCondition: 'low' | 'medium' | 'high';
  productWeight: number;
}

export interface ETAPredictionOutput {
  estimatedETA: number; // in hours
  bestRoute: string;
  fulfillmentScore: number;
  deliveryConfidence: number;
  alternateRoutes: string[];
}

// Warehouse Network Types
export interface WarehouseNode {
  id: string;
  type: 'warehouse' | 'hub' | 'customer';
  name: string;
  location: {
    latitude: number;
    longitude: number;
  };
  capacity?: number;
  utilization?: number;
  throughput?: number;
}

export interface DeliveryRoute {
  id: string;
  source: string;
  target: string;
  distance: number;
  estimatedTime: number;
  status: 'active' | 'inactive' | 'optimized';
}

export interface WarehouseNetwork {
  nodes: WarehouseNode[];
  edges: DeliveryRoute[];
  metrics: {
    totalActiveRoutes: number;
    averageDeliveryDistance: number;
    routeEfficiencyScore: number;
    peakCapacityUtilization: number;
    networkFulfillmentRate: number;
    averageHubProcessingTime: number;
    inventoryInTransit: number;
    nextDayDeliveryCoverage: number;
  };
}

// Dashboard Metrics Types
export interface DashboardMetrics {
  kpis: {
    totalOrders: number;
    conversionRate: number;
    averageETA: number;
    fulfillmentSuccessRate: number;
    warehouseUtilization: number;
    networkEfficiency: number;
    totalRevenue?: number;
    activeWarehouses?: number;
  };
  trends: {
    ordersTrend: number[];
    conversionTrend: number[];
    etaTrend: number[];
    fulfillmentTrend: number[];
    revenueTrend?: number[];
    warehouseUtilizationTrend?: number[];
  };
  timeRange: string;
}

// Filter Types
export interface AnalyticsFilters {
  startDate?: Date;
  endDate?: Date;
  warehouse?: string[];
  city?: string[];
  category?: string[];
  customerSegment?: string[];
}

// Response wrapper
export interface APIResponse<T> {
  data: T;
  status: number;
  message?: string;
}
