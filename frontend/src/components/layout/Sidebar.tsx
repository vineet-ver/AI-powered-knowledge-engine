'use client';

import { BarChart3, MessageSquare, TrendingUp, Database } from 'lucide-react';

type Tab = 'data-insight' | 'ai-chat' | 'trends' | 'knowledge-base';

interface SidebarProps {
  activeTab: Tab;
  setActiveTab: (tab: Tab) => void;
}

export default function Sidebar({ activeTab, setActiveTab }: SidebarProps) {
  const menuItems = [
    { id: 'data-insight' as Tab, icon: BarChart3, label: 'Data Insight' },
    { id: 'ai-chat' as Tab, icon: MessageSquare, label: 'AI Chat' },
    { id: 'trends' as Tab, icon: TrendingUp, label: 'Trends' },
    { id: 'knowledge-base' as Tab, icon: Database, label: 'Knowledge Base' },
  ];

  return (
    <aside className="fixed left-0 top-16 h-[calc(100vh-4rem)] w-64 glass-dark border-r border-white/10 p-4">
      <nav className="space-y-2">
        {menuItems.map((item) => {
          const Icon = item.icon;
          const isActive = activeTab === item.id;
          
          return (
            <button
              key={item.id}
              onClick={() => setActiveTab(item.id)}
              className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg transition-all ${
                isActive
                  ? 'bg-gradient-to-r from-blue-500/20 to-purple-500/20 border border-blue-400/30'
                  : 'hover:bg-white/5'
              }`}
            >
              <Icon className={`w-5 h-5 ${isActive ? 'text-blue-400' : 'text-gray-400'}`} />
              <span className={`font-medium ${isActive ? 'text-white' : 'text-gray-300'}`}>
                {item.label}
              </span>
            </button>
          );
        })}
      </nav>
    </aside>
  );
}
