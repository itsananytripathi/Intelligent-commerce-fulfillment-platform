'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import {
  BarChart3,
  Grid3X3,
  Zap,
  Package,
  Network,
  TrendingUp,
  Settings,
} from 'lucide-react';

export function Sidebar() {
  const pathname = usePathname();

  const navItems = [
    { href: '/dashboard', icon: Grid3X3, label: 'Dashboard' },
    { href: '/conversion', icon: Zap, label: 'Conversion Intelligence' },
    { href: '/fulfillment', icon: Package, label: 'Fulfillment Intelligence' },
    { href: '/network', icon: Network, label: 'Warehouse Network' },
    { href: '/analytics', icon: TrendingUp, label: 'Analytics' },
    { href: '/admin', icon: Settings, label: 'Admin' },
  ];

  return (
    <aside className="w-64 bg-sidebar border-r border-sidebar-border flex flex-col h-screen sticky top-0">
      {/* Logo */}
      <div className="px-6 py-8 border-b border-sidebar-border">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-lg bg-primary flex items-center justify-center">
            <BarChart3 className="w-6 h-6 text-primary-foreground" />
          </div>
          <div>
            <h1 className="font-bold text-foreground text-lg">ICFP</h1>
            <p className="text-xs text-muted-foreground">Platform</p>
          </div>
        </div>
      </div>

      {/* Navigation */}
      <nav className="flex-1 px-4 py-6 space-y-2 overflow-y-auto">
        {navItems.map((item) => {
          const isActive = pathname === item.href;
          const Icon = item.icon;

          return (
            <Link
              key={item.href}
              href={item.href}
              className={`flex items-center gap-3 px-4 py-3 rounded-lg transition-colors ${
                isActive
                  ? 'bg-primary text-primary-foreground'
                  : 'text-sidebar-foreground hover:bg-sidebar-accent/20'
              }`}
            >
              <Icon className="w-5 h-5" />
              <span className="text-sm font-medium">{item.label}</span>
            </Link>
          );
        })}
      </nav>

      {/* Footer */}
      <div className="px-4 py-4 border-t border-sidebar-border">
        <div className="flex items-center gap-3 px-4 py-3 rounded-lg bg-sidebar-accent/10">
          <div className="w-8 h-8 rounded-full bg-primary flex items-center justify-center">
            <span className="text-xs font-bold text-primary-foreground">U</span>
          </div>
          <div className="flex-1">
            <p className="text-xs font-medium text-sidebar-foreground">Admin</p>
            <p className="text-xs text-muted-foreground">admin@icfp.io</p>
          </div>
        </div>
      </div>
    </aside>
  );
}
