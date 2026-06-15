# ICFP - Intelligent Commerce & Fulfillment Platform

A world-class enterprise SaaS dashboard for conversion prediction, warehouse optimization, ETA prediction, and fulfillment analytics. Built with React 19, Next.js 16, and an AI agents architecture.

## Architecture Overview

### Frontend
- **Framework**: Next.js 16 with App Router
- **State Management**: React Hooks + Context API
- **Styling**: Tailwind CSS v4 with custom dark theme
- **Charts**: Recharts for data visualization
- **Animation**: Framer Motion for smooth transitions
- **Forms**: React Hook Form with Zod validation
- **Network Graph**: SVG-based interactive visualization

### Backend (FastAPI)
The platform is designed to integrate with a FastAPI backend that implements AI agents architecture.

## Project Structure

```
/vercel/share/v0-project/
├── app/
│   ├── dashboard/        # Executive Dashboard
│   ├── conversion/       # Conversion Intelligence
│   ├── fulfillment/      # Fulfillment Intelligence
│   ├── network/          # Warehouse Network Graph
│   ├── analytics/        # Analytics Center
│   ├── admin/            # Admin Control Center
│   ├── layout.tsx        # Root layout
│   ├── page.tsx          # Redirect to dashboard
│   └── globals.css       # Design tokens & theme
├── components/
│   ├── sidebar.tsx       # Navigation sidebar
│   ├── app-layout.tsx    # Main app wrapper
├── lib/
│   ├── api.ts            # API client & endpoints
│   ├── types.ts          # TypeScript definitions
│   └── mock-data.ts      # Mock data for development
└── package.json
```

## AI Agents Architecture

The backend implements 6 specialized AI agents:

1. **Supervisor Agent** - Orchestrates other agents and routes requests
2. **Conversion Intelligence Agent** - Handles conversion prediction logic
3. **Fulfillment Agent** - Calculates ETA and optimizes delivery routes
4. **Graph Route Agent** - Manages warehouse network topology
5. **Analytics Agent** - Aggregates data and generates insights
6. **Guardrail Agent** - Validates predictions and enforces business rules

## API Integration Points

The frontend is API-ready and will integrate with these FastAPI endpoints:

### Prediction Endpoints

#### POST /predict-conversion
Predicts purchase probability for a customer.

**Request:**
```json
{
  "customerId": "CUST-001",
  "age": 32,
  "income": 75000,
  "pagesViewed": 12,
  "productsViewed": 5,
  "cartValue": 450,
  "previousPurchases": 8,
  "lastVisitDaysAgo": 3
}
```

**Response:**
```json
{
  "purchaseProbability": 0.78,
  "riskScore": 0.22,
  "customerSegment": "High-Value",
  "recommendedAction": "Send personalized offer",
  "confidence": 0.92
}
```

#### POST /predict-eta
Predicts delivery ETA and optimizes routes.

**Request:**
```json
{
  "warehouseId": "WAREHOUSE-001",
  "customerLocation": {
    "latitude": 40.7128,
    "longitude": -74.006
  },
  "distance": 125,
  "trafficCondition": "medium",
  "productWeight": 2.5
}
```

**Response:**
```json
{
  "estimatedETA": 2.5,
  "bestRoute": "Route-A (Express)",
  "fulfillmentScore": 0.89,
  "deliveryConfidence": 0.95,
  "alternateRoutes": ["Route-B (Standard)", "Route-C (Economy)"]
}
```

### Data Endpoints

#### GET /warehouse-network
Returns Neo4j-inspired logistics graph.

**Query Parameters:**
- Optional filters for warehouse, region, status

**Response:**
```json
{
  "nodes": [
    {
      "id": "warehouse-1",
      "type": "warehouse",
      "name": "Central Warehouse",
      "location": { "latitude": 40.7128, "longitude": -74.006 },
      "capacity": 50000,
      "utilization": 0.72,
      "throughput": 850
    }
  ],
  "edges": [
    {
      "id": "route-1",
      "source": "warehouse-1",
      "target": "hub-1",
      "distance": 450,
      "estimatedTime": 6,
      "status": "active"
    }
  ],
  "metrics": {
    "totalActiveRoutes": 6,
    "averageDeliveryDistance": 527,
    "routeEfficiencyScore": 0.87,
    "peakCapacityUtilization": 0.72,
    "networkFulfillmentRate": 0.94,
    "averageHubProcessingTime": 4.2,
    "inventoryInTransit": 12500,
    "nextDayDeliveryCoverage": 0.89
  }
}
```

#### GET /dashboard-metrics
Returns aggregated KPIs and trends.

**Query Parameters:**
- `startDate`: ISO 8601 date
- `endDate`: ISO 8601 date
- `warehouse[]`: Warehouse IDs (array)
- `city[]`: Cities (array)
- `category[]`: Product categories (array)
- `customerSegment[]`: Customer segments (array)

**Response:**
```json
{
  "kpis": {
    "totalOrders": 12450,
    "conversionRate": 3.24,
    "averageETA": 2.8,
    "fulfillmentSuccessRate": 0.96,
    "warehouseUtilization": 0.68,
    "networkEfficiency": 0.87
  },
  "trends": {
    "ordersTrend": [8500, 8920, 9200, ...],
    "conversionTrend": [2.8, 2.95, 3.05, ...],
    "etaTrend": [3.2, 3.1, 3.0, ...],
    "fulfillmentTrend": [0.92, 0.93, 0.94, ...]
  },
  "timeRange": "Last 30 days"
}
```

## Development

### Setup

```bash
cd /vercel/share/v0-project
pnpm install
pnpm dev
```

The app will be available at `http://localhost:3000`

### Environment Variables

Create a `.env.local` file:

```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Connecting to FastAPI Backend

Update `/lib/api.ts` to configure your backend URL:

```typescript
export const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
```

### Replacing Mock Data

Currently, the app uses mock data from `/lib/mock-data.ts`. To connect to the backend:

1. Uncomment the API calls in each page component
2. Replace mock data references with actual API calls using the `fetchAPI` utility
3. Handle loading and error states appropriately

Example:
```typescript
// Replace mock data
const response = await fetchAPI<ConversionPredictionOutput>(
  `/predict-conversion`,
  {
    method: 'POST',
    body: JSON.stringify(formData),
  }
);
```

## Design System

### Color Palette
- **Background**: `#0a0e27` (Deep navy)
- **Card**: `#111530` (Darker navy)
- **Primary**: `#0ea5e9` (Cyan)
- **Secondary/Accent**: `#ff6b35` (Orange)
- **Success**: `#10b981` (Green)
- **Muted**: `#374151` (Gray)

### Typography
- **Font**: Geist (sans-serif)
- **Heading Scale**: 1.2x ratio
- **Line Height**: 1.5-1.6

### Components
All components use Tailwind CSS with design tokens defined in `globals.css`

## Pages

### 1. Dashboard (`/dashboard`)
Executive overview with 6 KPI cards and trend charts for orders and fulfillment.

### 2. Conversion Intelligence (`/conversion`)
AI-powered form to predict customer purchase probability with detailed scoring and recommendations.

### 3. Fulfillment Intelligence (`/fulfillment`)
Route optimization tool with ETA predictions, alternative routes, and delivery timeline visualization.

### 4. Warehouse Network (`/network`)
Neo4j-inspired interactive graph visualization of logistics network with node selection and route details.

### 5. Analytics Center (`/analytics`)
Advanced filtering and multi-metric trend analysis with performance insights.

### 6. Admin Control Center (`/admin`)
System monitoring, AI agents management (status toggling), and platform configuration.

## Performance Optimizations

- Server-side rendering for initial page load
- Client-side data fetching with loading states
- Memoized components with Framer Motion animations
- Recharts for efficient data visualization
- Tailwind CSS for optimized CSS delivery

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS Safari, Chrome Mobile)

## Future Enhancements

1. WebSocket integration for real-time data updates
2. Advanced filtering state persistence
3. Custom date range picker component
4. Export functionality for reports
5. Role-based access control
6. Dark/Light mode toggle
7. Mobile-responsive sidebar
8. API response caching with SWR

## Support

For API integration questions or feature requests, refer to the `/app/admin` page for FastAPI endpoint configuration details.
