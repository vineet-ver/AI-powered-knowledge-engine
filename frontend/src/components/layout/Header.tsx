'use client';

import { Brain } from 'lucide-react';

export default function Header() {
  return (
    <header className="glass sticky top-0 z-50 px-6 py-4 border-b border-white/10">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="p-2 rounded-lg bg-gradient-to-br from-blue-500 to-purple-600">
            <Brain className="w-6 h-6 text-white" />
          </div>
          <div>
            <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent">
              InsightSphere
            </h1>
            <p className="text-xs text-gray-400">AI-Powered Knowledge Engine</p>
          </div>
        </div>
        <div className="flex items-center gap-4">
          <div className="glass-dark px-4 py-2 rounded-lg">
            <p className="text-sm text-gray-300">Status: <span className="text-green-400">●</span> Online</p>
          </div>
        </div>
      </div>
    </header>
  );
}
