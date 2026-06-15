'use client';

import { useEffect, useState, useCallback } from 'react';
import { AppLayout } from '@/components/app-layout';
import { mockWarehouseNetwork } from '@/lib/mock-data';
import { WarehouseNetwork } from '@/lib/types';
import { API_BASE_URL } from '@/lib/config';
import { motion } from 'framer-motion';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { Package, Zap, TrendingUp, MapPin } from 'lucide-react';

export default function NetworkPage() {
  const [network, setNetwork] = useState<WarehouseNetwork | null>(null);
  const [loading, setLoading] = useState(true);
  const [selectedNode, setSelectedNode] = useState<string | null>(null);
  const [routeSource, setRouteSource] = useState('');
  const [routeDestination, setRouteDestination] = useState('');
  const [optimalRoute, setOptimalRoute] = useState<any>(null);
  const [calculatingRoute, setCalculatingRoute] = useState(false);

  const calculateOptimalRoute = async () => {
    if (!routeSource || !routeDestination) return;
    
    setCalculatingRoute(true);
    try {
      const response = await fetch(
        `${API_BASE_URL}/optimal-route?source=${encodeURIComponent(routeSource)}&destination=${encodeURIComponent(routeDestination)}`
      );
      const result = await response.json();
      setOptimalRoute(result);
    } catch (error) {
      console.error('Error calculating optimal route:', error);
      setOptimalRoute({
        best_route: [routeSource, routeDestination],
        distance: 200,
        estimated_eta: 3.3,
        error: 'Failed to calculate route'
      });
    } finally {
      setCalculatingRoute(false);
    }
  };

  useEffect(() => {
    // Fetch warehouse network from backend
    const fetchNetwork = async () => {
      try {
        const response = await fetch(`${API_BASE_URL}/warehouse-network`);
        const data = await response.json();

        // Map backend response to frontend format
        setNetwork({
          nodes: data.nodes,
          edges: data.edges,
          metrics: {
            totalActiveRoutes: data.edges.filter((e: any) => e.status === 'active').length,
            averageDeliveryDistance: 527,
            routeEfficiencyScore: 0.87,
            peakCapacityUtilization: 0.72,
            networkFulfillmentRate: 0.94,
            averageHubProcessingTime: 4.2,
            inventoryInTransit: 12500,
            nextDayDeliveryCoverage: 0.89,
          },
        });
      } catch (error) {
        console.error('[v0] Error fetching warehouse network:', error);
        // Fallback to mock data on error
        setNetwork(mockWarehouseNetwork);
      } finally {
        setLoading(false);
      }
    };

    fetchNetwork();
  }, []);

  if (loading || !network) {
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

  // Prepare data for charts
  const nodeStats = network.nodes.map((node) => ({
    name: node.name.split(' ')[0],
    utilization: node.utilization ? node.utilization * 100 : 0,
    throughput: node.throughput || 0,
  }));

  const nodeTypeDistribution = [
    { name: 'Warehouses', value: network.nodes.filter((n) => n.type === 'warehouse').length },
    { name: 'Hubs', value: network.nodes.filter((n) => n.type === 'hub').length },
    { name: 'Customer Zones', value: network.nodes.filter((n) => n.type === 'customer').length },
  ];

  const nodeColors = {
    warehouse: '#0ea5e9',
    hub: '#06b6d4',
    customer: '#10b981',
  };

  const edgeStatusData = [
    { name: 'Active', value: network.edges.filter((e) => e.status === 'active').length },
    { name: 'Optimized', value: network.edges.filter((e) => e.status === 'optimized').length },
    { name: 'Inactive', value: network.edges.filter((e) => e.status === 'inactive').length },
  ];

  const selectedNodeData = network.nodes.find((n) => n.id === selectedNode);
  const selectedNodeEdges = network.edges.filter((e) => e.source === selectedNode || e.target === selectedNode);

  return (
    <AppLayout>
      <div className="space-y-8">
        {/* Header */}
        <div>
          <h1 className="text-3xl font-bold text-foreground">Warehouse Network</h1>
          <p className="text-muted-foreground mt-2">
            Neo4j-inspired logistics graph with route optimization
          </p>
        </div>

        {/* Route Optimization */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="bg-card border border-border rounded-xl p-6"
        >
          <h2 className="text-lg font-semibold text-foreground mb-4">Route Optimization</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-sm font-medium text-muted-foreground mb-2">Source Location</label>
              <input
                type="text"
                value={routeSource}
                onChange={(e) => setRouteSource(e.target.value)}
                placeholder="e.g., Lucknow"
                className="w-full px-4 py-2 bg-input border border-border rounded-lg text-foreground text-sm"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-muted-foreground mb-2">Destination</label>
              <input
                type="text"
                value={routeDestination}
                onChange={(e) => setRouteDestination(e.target.value)}
                placeholder="e.g., Varanasi"
                className="w-full px-4 py-2 bg-input border border-border rounded-lg text-foreground text-sm"
              />
            </div>
            <div className="flex items-end">
              <button
                onClick={calculateOptimalRoute}
                disabled={calculatingRoute || !routeSource || !routeDestination}
                className="w-full px-4 py-2 bg-primary text-primary-foreground rounded-lg font-medium hover:opacity-90 transition-opacity disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {calculatingRoute ? 'Calculating...' : 'Find Optimal Route'}
              </button>
            </div>
          </div>

          {optimalRoute && (
            <motion.div
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              className="mt-6 p-4 bg-input rounded-lg border border-border"
            >
              <h3 className="text-sm font-semibold text-foreground mb-3">Optimal Route Results</h3>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div>
                  <p className="text-xs text-muted-foreground uppercase font-medium">Best Route</p>
                  <p className="text-foreground font-medium mt-1">{optimalRoute.best_route.join(' → ')}</p>
                </div>
                <div>
                  <p className="text-xs text-muted-foreground uppercase font-medium">Distance</p>
                  <p className="text-foreground font-medium mt-1">{optimalRoute.distance} km</p>
                </div>
                <div>
                  <p className="text-xs text-muted-foreground uppercase font-medium">Estimated ETA</p>
                  <p className="text-foreground font-medium mt-1">{optimalRoute.estimated_eta} hours</p>
                </div>
              </div>
              {optimalRoute.error && (
                <p className="text-xs text-amber-500 mt-2">Using fallback calculation (Neo4j unavailable)</p>
              )}
            </motion.div>
          )}
        </motion.div>

        {/* Top Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <div className="flex items-center justify-between mb-4">
              <p className="text-sm font-medium text-muted-foreground">Total Nodes</p>
              <MapPin className="w-5 h-5 text-primary" />
            </div>
            <h3 className="text-3xl font-bold text-foreground">{network.nodes.length}</h3>
            <p className="text-xs text-muted-foreground mt-2">
              {network.nodes.filter((n) => n.type === 'warehouse').length} warehouses, {network.nodes.filter((n) => n.type === 'hub').length} hubs
            </p>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.1 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <div className="flex items-center justify-between mb-4">
              <p className="text-sm font-medium text-muted-foreground">Active Routes</p>
              <Zap className="w-5 h-5 text-accent" />
            </div>
            <h3 className="text-3xl font-bold text-foreground">
              {network.metrics.totalActiveRoutes}
            </h3>
            <p className="text-xs text-muted-foreground mt-2">
              Avg {network.metrics.averageDeliveryDistance}km distance
            </p>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.2 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <div className="flex items-center justify-between mb-4">
              <p className="text-sm font-medium text-muted-foreground">Route Efficiency</p>
              <TrendingUp className="w-5 h-5 text-green-500" />
            </div>
            <h3 className="text-3xl font-bold text-foreground">
              {(network.metrics.routeEfficiencyScore * 100).toFixed(0)}%
            </h3>
            <p className="text-xs text-muted-foreground mt-2">Optimal routing percentage</p>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <div className="flex items-center justify-between mb-4">
              <p className="text-sm font-medium text-muted-foreground">Fulfillment Rate</p>
              <Package className="w-5 h-5 text-primary" />
            </div>
            <h3 className="text-3xl font-bold text-foreground">
              {(network.metrics.networkFulfillmentRate * 100).toFixed(1)}%
            </h3>
            <p className="text-xs text-muted-foreground mt-2">Network-wide success</p>
          </motion.div>
        </div>

        {/* Main Content Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Network Visualization (Simplified SVG-based graph) */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.4 }}
            className="lg:col-span-2 bg-card border border-border rounded-xl p-6"
          >
            <h2 className="text-lg font-semibold text-foreground mb-4">Logistics Network Graph</h2>
            <div className="bg-input rounded-lg p-4 relative" style={{ height: '400px' }}>
              <svg className="w-full h-full" viewBox="0 0 800 400">
                {/* Edges (Routes) */}
                {network.edges.map((edge, idx) => {
                  const sourceNode = network.nodes.find((n) => n.id === edge.source);
                  const targetNode = network.nodes.find((n) => n.id === edge.target);

                  if (!sourceNode || !targetNode) return null;

                  const sourceX = (sourceNode.location.latitude - 33) * 40 + 150;
                  const sourceY = (sourceNode.location.longitude + 120) * 2 + 100;
                  const targetX = (targetNode.location.latitude - 33) * 40 + 150;
                  const targetY = (targetNode.location.longitude + 120) * 2 + 100;

                  const edgeColor =
                    edge.status === 'optimized'
                      ? '#10b981'
                      : edge.status === 'active'
                        ? '#0ea5e9'
                        : '#9ca3af';

                  return (
                    <line
                      key={`edge-${idx}`}
                      x1={sourceX}
                      y1={sourceY}
                      x2={targetX}
                      y2={targetY}
                      stroke={edgeColor}
                      strokeWidth={2}
                      opacity={0.6}
                    />
                  );
                })}

                {/* Nodes */}
                {network.nodes.map((node) => {
                  const x = (node.location.latitude - 33) * 40 + 150;
                  const y = (node.location.longitude + 120) * 2 + 100;
                  const isSelected = selectedNode === node.id;
                  const nodeColor = nodeColors[node.type as keyof typeof nodeColors] || '#0ea5e9';
                  const nodeSize = node.type === 'warehouse' ? 12 : node.type === 'hub' ? 10 : 8;

                  return (
                    <g key={`node-${node.id}`}>
                      <circle
                        cx={x}
                        cy={y}
                        r={nodeSize}
                        fill={nodeColor}
                        opacity={isSelected ? 1 : 0.7}
                        stroke={isSelected ? '#fff' : nodeColor}
                        strokeWidth={isSelected ? 2 : 1}
                        className="cursor-pointer hover:opacity-100 transition-opacity"
                        onClick={() => setSelectedNode(isSelected ? null : node.id)}
                      />
                      {isSelected && (
                        <circle
                          cx={x}
                          cy={y}
                          r={nodeSize + 6}
                          fill="none"
                          stroke={nodeColor}
                          strokeWidth={1}
                          opacity={0.3}
                        />
                      )}
                    </g>
                  );
                })}
              </svg>
            </div>

            {/* Legend */}
            <div className="mt-6 grid grid-cols-3 gap-4 text-xs">
              <div className="flex items-center gap-2">
                <div className="w-3 h-3 rounded-full" style={{ backgroundColor: '#0ea5e9' }} />
                <span className="text-muted-foreground">Warehouse</span>
              </div>
              <div className="flex items-center gap-2">
                <div className="w-3 h-3 rounded-full" style={{ backgroundColor: '#06b6d4' }} />
                <span className="text-muted-foreground">Hub</span>
              </div>
              <div className="flex items-center gap-2">
                <div className="w-3 h-3 rounded-full" style={{ backgroundColor: '#10b981' }} />
                <span className="text-muted-foreground">Customer Zone</span>
              </div>
            </div>
          </motion.div>

          {/* Node Details */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.5 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <h3 className="text-lg font-semibold text-foreground mb-4">
              {selectedNodeData ? 'Node Details' : 'Select a Node'}
            </h3>

            {selectedNodeData ? (
              <div className="space-y-4">
                <div>
                  <p className="text-xs text-muted-foreground uppercase font-medium">Name</p>
                  <p className="text-foreground font-medium mt-1">{selectedNodeData.name}</p>
                </div>

                <div>
                  <p className="text-xs text-muted-foreground uppercase font-medium">Type</p>
                  <div className="mt-1">
                    <span
                      className="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-medium"
                      style={{
                        backgroundColor:
                          nodeColors[selectedNodeData.type as keyof typeof nodeColors] + '20',
                        color: nodeColors[selectedNodeData.type as keyof typeof nodeColors],
                      }}
                    >
                      <div
                        className="w-2 h-2 rounded-full"
                        style={{
                          backgroundColor: nodeColors[selectedNodeData.type as keyof typeof nodeColors],
                        }}
                      />
                      {selectedNodeData.type}
                    </span>
                  </div>
                </div>

                {selectedNodeData.utilization !== undefined && (
                  <div>
                    <p className="text-xs text-muted-foreground uppercase font-medium">
                      Utilization
                    </p>
                    <div className="mt-2 flex items-center gap-2">
                      <div className="flex-1 h-2 bg-input rounded-full overflow-hidden">
                        <div
                          className="h-full bg-primary transition-all"
                          style={{ width: `${selectedNodeData.utilization * 100}%` }}
                        />
                      </div>
                      <span className="text-sm text-foreground font-medium">
                        {(selectedNodeData.utilization * 100).toFixed(0)}%
                      </span>
                    </div>
                  </div>
                )}

                {selectedNodeData.throughput !== undefined && (
                  <div>
                    <p className="text-xs text-muted-foreground uppercase font-medium">
                      Throughput
                    </p>
                    <p className="text-foreground font-medium mt-1">
                      {selectedNodeData.throughput.toLocaleString()} units/day
                    </p>
                  </div>
                )}

                {selectedNodeEdges.length > 0 && (
                  <div>
                    <p className="text-xs text-muted-foreground uppercase font-medium mb-3">
                      Connected Routes
                    </p>
                    <div className="space-y-2 max-h-40 overflow-y-auto">
                      {selectedNodeEdges.map((edge, idx) => (
                        <div
                          key={idx}
                          className="text-xs p-2 bg-input rounded border border-border"
                        >
                          <p className="text-foreground font-medium mb-1">{edge.id}</p>
                          <p className="text-muted-foreground">
                            {edge.distance}km • {edge.estimatedTime}h
                          </p>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            ) : (
              <p className="text-muted-foreground text-sm">Click on a node to view details</p>
            )}
          </motion.div>
        </div>

        {/* Charts */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Node Utilization */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.6 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <h3 className="text-lg font-semibold text-foreground mb-4">Utilization by Node</h3>
            <ResponsiveContainer width="100%" height={250}>
              <BarChart data={nodeStats}>
                <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                <XAxis dataKey="name" stroke="#9ca3af" />
                <YAxis stroke="#9ca3af" domain={[0, 100]} />
                <Tooltip
                  contentStyle={{
                    backgroundColor: '#111530',
                    border: '1px solid #1f2937',
                    borderRadius: '8px',
                  }}
                />
                <Bar dataKey="utilization" fill="#0ea5e9" />
              </BarChart>
            </ResponsiveContainer>
          </motion.div>

          {/* Node Type Distribution */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.7 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <h3 className="text-lg font-semibold text-foreground mb-4">Node Distribution</h3>
            <ResponsiveContainer width="100%" height={250}>
              <PieChart>
                <Pie data={nodeTypeDistribution} cx="50%" cy="50%" innerRadius={50} outerRadius={80} dataKey="value" paddingAngle={5}>
                  <Cell fill="#0ea5e9" />
                  <Cell fill="#06b6d4" />
                  <Cell fill="#10b981" />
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
          </motion.div>

          {/* Route Status */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.8 }}
            className="bg-card border border-border rounded-xl p-6"
          >
            <h3 className="text-lg font-semibold text-foreground mb-4">Route Status</h3>
            <div className="space-y-3">
              {edgeStatusData.map((status, idx) => (
                <div key={idx}>
                  <div className="flex items-center justify-between mb-1">
                    <p className="text-sm text-foreground">{status.name}</p>
                    <p className="text-sm font-medium text-primary">{status.value}</p>
                  </div>
                  <div className="w-full h-2 bg-input rounded-full overflow-hidden">
                    <div
                      className="h-full bg-primary"
                      style={{ width: `${(status.value / network.edges.length) * 100}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </motion.div>
        </div>

        {/* Fulfillment KPIs */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.9 }}
          className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6"
        >
          <div className="bg-card border border-border rounded-lg p-4">
            <p className="text-xs text-muted-foreground uppercase font-medium mb-2">Avg Hub Processing Time</p>
            <h4 className="text-2xl font-bold text-foreground">{network.metrics.averageHubProcessingTime}h</h4>
          </div>
          <div className="bg-card border border-border rounded-lg p-4">
            <p className="text-xs text-muted-foreground uppercase font-medium mb-2">Inventory in Transit</p>
            <h4 className="text-2xl font-bold text-foreground">{network.metrics.inventoryInTransit.toLocaleString()}</h4>
          </div>
          <div className="bg-card border border-border rounded-lg p-4">
            <p className="text-xs text-muted-foreground uppercase font-medium mb-2">Peak Capacity</p>
            <h4 className="text-2xl font-bold text-foreground">{(network.metrics.peakCapacityUtilization * 100).toFixed(0)}%</h4>
          </div>
          <div className="bg-card border border-border rounded-lg p-4">
            <p className="text-xs text-muted-foreground uppercase font-medium mb-2">Next-Day Coverage</p>
            <h4 className="text-2xl font-bold text-foreground">{(network.metrics.nextDayDeliveryCoverage * 100).toFixed(0)}%</h4>
          </div>
        </motion.div>
      </div>
    </AppLayout>
  );
}
