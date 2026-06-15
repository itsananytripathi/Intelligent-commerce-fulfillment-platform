'use client';

import { useState, useEffect } from 'react';
import { AppLayout } from '@/components/app-layout';
import { API_BASE_URL } from '@/lib/config';
import { motion } from 'framer-motion';
import { Settings, Users, Database, AlertTriangle, CheckCircle, Clock } from 'lucide-react';

export default function AdminPage() {
  const [systemStatus, setSystemStatus] = useState<
    'operational' | 'degraded' | 'maintenance'
  >('operational');
  const [settings, setSettings] = useState({
    conversionThreshold: 0.7,
    etaPrecision: 'high' as 'low' | 'medium' | 'high',
    warehouseSync: true,
    autoOptimization: true,
    alertsEnabled: true,
  });

  const [agentStatus, setAgentStatus] = useState({
    supervisor: 'active',
    conversion: 'active',
    fulfillment: 'active',
    graph: 'idle',
    analytics: 'active',
    guardrail: 'active',
  });

  // Fetch agent status from backend
  useEffect(() => {
    const fetchAgentStatus = async () => {
      try {
        const response = await fetch(`${API_BASE_URL}/agent-status`);
        const data = await response.json();
        
        // Map backend response to frontend format
        setAgentStatus({
          supervisor: data.supervisor || 'inactive',
          conversion: data.conversion || 'inactive',
          fulfillment: data.fulfillment || 'inactive',
          graph: 'idle', // Graph agent not yet implemented in backend
          analytics: data.analytics || 'inactive',
          guardrail: data.guardrail || 'inactive',
        });
      } catch (error) {
        console.error('Error fetching agent status:', error);
        // Keep default status on error
      }
    };

    fetchAgentStatus();
    // Poll every 10 seconds for updates
    const interval = setInterval(fetchAgentStatus, 10000);
    return () => clearInterval(interval);
  }, []);

  const toggleSetting = (key: keyof typeof settings) => {
    if (typeof settings[key] === 'boolean') {
      setSettings((prev) => ({
        ...prev,
        [key]: !prev[key],
      }));
    }
  };

  const systemStatusColor = {
    operational: 'bg-green-500/10 border-green-500/20 text-green-500',
    degraded: 'bg-amber-500/10 border-amber-500/20 text-amber-500',
    maintenance: 'bg-blue-500/10 border-blue-500/20 text-blue-500',
  };

  const agentStatusColor = {
    active: 'bg-green-500/10 border-green-500/20 text-green-500',
    idle: 'bg-gray-500/10 border-gray-500/20 text-gray-500',
    error: 'bg-red-500/10 border-red-500/20 text-red-500',
  };

  const agents = [
    {
      name: 'Supervisor Agent',
      description: 'Orchestrates all agents and routes requests',
      icon: Settings,
    },
    {
      name: 'Conversion Intelligence Agent',
      description: 'Handles conversion prediction logic',
      icon: Zap,
    },
    {
      name: 'Fulfillment Agent',
      description: 'Manages ETA and delivery optimization',
      icon: Package,
    },
    {
      name: 'Graph Route Agent',
      description: 'Manages warehouse network topology',
      icon: Network,
    },
    {
      name: 'Analytics Agent',
      description: 'Aggregates data and generates insights',
      icon: TrendingUp,
    },
    {
      name: 'Guardrail Agent',
      description: 'Validates predictions and enforces rules',
      icon: Shield,
    },
  ];

  const agentKeys = Object.keys(agentStatus) as Array<keyof typeof agentStatus>;

  return (
    <AppLayout>
      <div className="space-y-8">
        {/* Header */}
        <div>
          <h1 className="text-3xl font-bold text-foreground">Admin Control Center</h1>
          <p className="text-muted-foreground mt-2">
            System monitoring, AI agents management, and platform configuration
          </p>
        </div>

        {/* System Status */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className={`border rounded-xl p-6 ${systemStatusColor[systemStatus]}`}
        >
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              {systemStatus === 'operational' && (
                <CheckCircle className="w-6 h-6" />
              )}
              {systemStatus === 'degraded' && (
                <AlertTriangle className="w-6 h-6" />
              )}
              {systemStatus === 'maintenance' && (
                <Clock className="w-6 h-6" />
              )}
              <div>
                <h2 className="font-semibold">System Status</h2>
                <p className="text-sm opacity-90">
                  {systemStatus === 'operational'
                    ? 'All systems operational'
                    : systemStatus === 'degraded'
                      ? 'Performance degradation detected'
                      : 'Maintenance mode active'}
                </p>
              </div>
            </div>
            <button
              onClick={() => {
                const statuses: Array<'operational' | 'degraded' | 'maintenance'> = [
                  'operational',
                  'degraded',
                  'maintenance',
                ];
                const currentIndex = statuses.indexOf(systemStatus);
                setSystemStatus(statuses[(currentIndex + 1) % statuses.length]);
              }}
              className="px-4 py-2 bg-current/20 border border-current rounded-lg font-medium hover:opacity-80 transition-opacity"
            >
              Change Status
            </button>
          </div>
        </motion.div>

        {/* AI Agents */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
          className="space-y-4"
        >
          <h2 className="text-2xl font-bold text-foreground">AI Agents</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {agents.map((agent, idx) => {
              const agentKey = agentKeys[idx];
              const status = agentStatus[agentKey];
              const statusColor = agentStatusColor[status as keyof typeof agentStatusColor];
              const Icon = agent.icon;

              return (
                <motion.div
                  key={agent.name}
                  initial={{ opacity: 0, scale: 0.95 }}
                  animate={{ opacity: 1, scale: 1 }}
                  transition={{ delay: 0.1 + idx * 0.05 }}
                  className="bg-card border border-border rounded-lg p-4 hover:border-primary/50 transition-colors"
                >
                  <div className="flex items-start justify-between mb-3">
                    <div className="flex items-center gap-2">
                      <Icon className="w-5 h-5 text-primary" />
                      <h3 className="font-medium text-foreground text-sm">{agent.name}</h3>
                    </div>
                    <div
                      className={`px-2 py-1 rounded text-xs font-medium border ${statusColor}`}
                    >
                      {status}
                    </div>
                  </div>
                  <p className="text-xs text-muted-foreground">{agent.description}</p>
                  <button
                    onClick={() => {
                      setAgentStatus((prev) => ({
                        ...prev,
                        [agentKey]:
                          prev[agentKey] === 'active'
                            ? 'idle'
                            : prev[agentKey] === 'idle'
                              ? 'error'
                              : 'active',
                      }));
                    }}
                    className="mt-4 w-full px-3 py-1.5 bg-primary/10 border border-primary/20 text-primary rounded text-xs font-medium hover:bg-primary/20 transition-colors"
                  >
                    Toggle Status
                  </button>
                </motion.div>
              );
            })}
          </div>
        </motion.div>

        {/* Settings */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="bg-card border border-border rounded-xl p-6"
        >
          <h2 className="text-2xl font-bold text-foreground mb-6">Platform Settings</h2>

          <div className="space-y-6">
            {/* Conversion Threshold */}
            <div>
              <div className="flex items-center justify-between mb-3">
                <label className="font-medium text-foreground">
                  Conversion Prediction Threshold
                </label>
                <span className="text-sm text-primary font-semibold">
                  {(settings.conversionThreshold * 100).toFixed(0)}%
                </span>
              </div>
              <input
                type="range"
                min="0"
                max="1"
                step="0.1"
                value={settings.conversionThreshold}
                onChange={(e) =>
                  setSettings((prev) => ({
                    ...prev,
                    conversionThreshold: parseFloat(e.target.value),
                  }))
                }
                className="w-full h-2 bg-input rounded-lg appearance-none cursor-pointer accent-primary"
              />
              <p className="text-xs text-muted-foreground mt-2">
                Minimum confidence level for conversion predictions
              </p>
            </div>

            {/* ETA Precision */}
            <div>
              <label className="block font-medium text-foreground mb-3">
                ETA Prediction Precision
              </label>
              <div className="flex gap-3">
                {['low', 'medium', 'high'].map((level) => (
                  <button
                    key={level}
                    onClick={() =>
                      setSettings((prev) => ({
                        ...prev,
                        etaPrecision: level as typeof settings.etaPrecision,
                      }))
                    }
                    className={`px-4 py-2 rounded-lg font-medium text-sm transition-colors ${
                      settings.etaPrecision === level
                        ? 'bg-primary text-primary-foreground'
                        : 'bg-input border border-border text-foreground hover:border-primary'
                    }`}
                  >
                    {level.charAt(0).toUpperCase() + level.slice(1)}
                  </button>
                ))}
              </div>
              <p className="text-xs text-muted-foreground mt-2">
                Higher precision increases computational load
              </p>
            </div>

            {/* Boolean Settings */}
            <div className="space-y-4">
              {[
                {
                  key: 'warehouseSync',
                  label: 'Real-time Warehouse Sync',
                  description: 'Continuously sync warehouse network data',
                },
                {
                  key: 'autoOptimization',
                  label: 'Auto Route Optimization',
                  description: 'Automatically optimize routes as conditions change',
                },
                {
                  key: 'alertsEnabled',
                  label: 'Enable System Alerts',
                  description: 'Receive alerts for anomalies and errors',
                },
              ].map((setting) => (
                <div key={setting.key} className="flex items-center justify-between">
                  <div>
                    <p className="font-medium text-foreground">{setting.label}</p>
                    <p className="text-xs text-muted-foreground mt-1">
                      {setting.description}
                    </p>
                  </div>
                  <button
                    onClick={() => toggleSetting(setting.key as keyof typeof settings)}
                    className={`px-4 py-2 rounded-lg font-medium text-sm transition-colors ${
                      settings[setting.key as keyof typeof settings]
                        ? 'bg-green-500/10 border border-green-500/20 text-green-500'
                        : 'bg-gray-500/10 border border-gray-500/20 text-gray-500'
                    }`}
                  >
                    {settings[setting.key as keyof typeof settings] ? 'On' : 'Off'}
                  </button>
                </div>
              ))}
            </div>
          </div>

          {/* Save Button */}
          <button className="mt-8 w-full px-6 py-3 bg-primary text-primary-foreground rounded-lg font-medium hover:opacity-90 transition-opacity">
            Save Settings
          </button>
        </motion.div>

        {/* API Configuration */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="bg-card border border-border rounded-xl p-6"
        >
          <h2 className="text-2xl font-bold text-foreground mb-6">FastAPI Integration</h2>

          <div className="space-y-4">
            <div className="bg-input rounded-lg p-4">
              <p className="text-xs text-muted-foreground uppercase font-medium mb-2">
                Base URL
              </p>
              <input
                type="text"
                defaultValue="http://localhost:8000"
                className="w-full px-3 py-2 bg-background border border-border rounded-lg text-foreground text-sm"
              />
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {[
                { endpoint: 'POST /predict-conversion', status: 'Ready' },
                { endpoint: 'POST /predict-eta', status: 'Ready' },
                { endpoint: 'GET /warehouse-network', status: 'Ready' },
                { endpoint: 'GET /dashboard-metrics', status: 'Ready' },
              ].map((api, idx) => (
                <div key={idx} className="p-3 bg-input rounded-lg border border-border">
                  <p className="text-xs text-muted-foreground uppercase font-medium">
                    {api.endpoint}
                  </p>
                  <div className="flex items-center justify-between mt-2">
                    <span className="text-xs text-foreground">{api.status}</span>
                    <span className="inline-flex items-center gap-1 px-2 py-1 rounded text-xs font-medium bg-green-500/10 border border-green-500/20 text-green-500">
                      <CheckCircle className="w-3 h-3" />
                      Connected
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>

          <button className="mt-6 px-6 py-2 bg-primary/10 border border-primary/20 text-primary rounded-lg font-medium hover:bg-primary/20 transition-colors">
            Test Connection
          </button>
        </motion.div>
      </div>
    </AppLayout>
  );
}

// Placeholder icons - replace with actual lucide icons
const Zap = () => (
  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
  </svg>
);
const Package = () => (
  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m0 10v10l8 4" />
  </svg>
);
const Network = () => (
  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
  </svg>
);
const TrendingUp = () => (
  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
  </svg>
);
const Shield = () => (
  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
  </svg>
);
