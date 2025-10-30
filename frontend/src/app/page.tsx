'use client';

import { useState } from 'react';
import Header from '@/components/layout/Header';
import Sidebar from '@/components/layout/Sidebar';
import DataInsight from '@/components/tabs/DataInsight';
import AIChat from '@/components/tabs/AIChat';
import Trends from '@/components/tabs/Trends';
import KnowledgeBase from '@/components/tabs/KnowledgeBase';

type Tab = 'data-insight' | 'ai-chat' | 'trends' | 'knowledge-base';

export default function Home() {
  const [activeTab, setActiveTab] = useState<Tab>('data-insight');

  const renderTab = () => {
    switch (activeTab) {
      case 'data-insight':
        return <DataInsight />;
      case 'ai-chat':
        return <AIChat />;
      case 'trends':
        return <Trends />;
      case 'knowledge-base':
        return <KnowledgeBase />;
      default:
        return <DataInsight />;
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-blue-900 to-purple-900">
      <Header />
      <div className="flex">
        <Sidebar activeTab={activeTab} setActiveTab={setActiveTab} />
        <main className="flex-1 p-6 ml-64">
          {renderTab()}
        </main>
      </div>
    </div>
  );
}
