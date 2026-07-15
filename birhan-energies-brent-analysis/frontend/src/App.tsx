import React, { useEffect, useState } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ReferenceLine, ResponsiveContainer } from 'recharts';
import { AlertTriangle, TrendingUp, Calendar, Zap, RefreshCw } from 'lucide-react';

interface PricePoint {
  date: string;
  price: number;
}

interface MarketEvent {
  date: string;
  event: string;
  category: string;
  context: string;
}

interface ModelSummary {
  change_point: {
    most_probable_date: string;
    pre_regime_mean_usd: number;
    post_regime_mean_usd: number;
    percentage_increase: number;
    volatility_sigma_usd: number;
  };
}

function App() {
  const [prices, setPrices] = useState<PricePoint[]>([]);
  const [events, setEvents] = useState<MarketEvent[]>([]);
  const [model, setModel] = useState<ModelSummary | null>(null);
  const [selectedEvent, setSelectedEvent] = useState<MarketEvent | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Fetch from Flask API
    Promise.all([
      fetch('http://localhost:5000/api/v1/prices?resample=W').then(res => res.json()),
      fetch('http://localhost:5000/api/v1/events').then(res => res.json()),
      fetch('http://localhost:5000/api/v1/model-summary').then(res => res.json())
    ])
      .then(([priceRes, eventRes, modelRes]) => {
        setPrices(priceRes.data);
        setEvents(eventRes.events);
        setModel(modelRes);
        setLoading(false);
      })
      .catch(err => {
        console.error("Error loading API metrics:", err);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen bg-slate-900 flex flex-col items-center justify-center text-white">
        <RefreshCw className="animate-spin h-8 w-8 text-amber-500 mb-4" />
        <p className="text-slate-400">Loading Birhan Energies Market Pipeline...</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 p-6">
      {/* Header */}
      <header className="max-w-7xl mx-auto mb-8 flex flex-col md:flex-row md:items-center md:justify-between border-b border-slate-800 pb-6">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <span className="h-3 w-3 rounded-full bg-emerald-500 animate-pulse"></span>
            <span className="text-xs font-semibold tracking-wider text-emerald-400 uppercase">Live Pipeline</span>
          </div>
          <h1 className="text-3xl font-extrabold text-white">Birhan Energies</h1>
          <p className="text-sm text-slate-400">Brent Crude Oil Quantitative Structural Break Explorer</p>
        </div>
        <div className="mt-4 md:mt-0 p-3 bg-slate-900 border border-slate-800 rounded-lg flex items-center gap-3">
          <Calendar className="text-amber-500" />
          <div>
            <div className="text-xs text-slate-500">MCMC Model Target</div>
            <div className="text-sm font-semibold text-white">1987 - 2022 (Weekly Resampled)</div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-4 gap-6">
        {/* KPI Row */}
        <div className="lg:col-span-4 grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="bg-slate-900 p-4 border border-slate-800 rounded-xl">
            <div className="text-xs text-slate-400 mb-1">Detected Switch Point</div>
            <div className="text-xl font-bold text-amber-400">{model?.change_point.most_probable_date}</div>
            <div className="text-xs text-emerald-400 mt-1">MCMC Posterior Peak</div>
          </div>
          <div className="bg-slate-900 p-4 border border-slate-800 rounded-xl">
            <div className="text-xs text-slate-400 mb-1">Pre-Break Mean Price</div>
            <div className="text-xl font-bold text-white">${model?.change_point.pre_regime_mean_usd.toFixed(2)}</div>
            <div className="text-xs text-slate-500 mt-1">1987 - Mar 2005 Regime</div>
          </div>
          <div className="bg-slate-900 p-4 border border-slate-800 rounded-xl">
            <div className="text-xs text-slate-400 mb-1">Post-Break Mean Price</div>
            <div className="text-xl font-bold text-white">${model?.change_point.post_regime_mean_usd.toFixed(2)}</div>
            <div className="text-xs text-slate-500 mt-1">Mar 2005 - 2022 Regime</div>
          </div>
          <div className="bg-slate-900 p-4 border border-slate-800 rounded-xl">
            <div className="text-xs text-slate-400 mb-1">Structural Value Leap</div>
            <div className="text-xl font-bold text-emerald-400">+{model?.change_point.percentage_increase.toFixed(1)}%</div>
            <div className="text-xs text-slate-500 mt-1">Net Base Pricing Shift</div>
          </div>
        </div>

        {/* Dynamic Charting Container */}
        <div className="lg:col-span-3 bg-slate-900 p-6 border border-slate-800 rounded-2xl flex flex-col">
          <div className="flex items-center justify-between mb-6">
            <div>
              <h2 className="text-lg font-bold text-white">Historical Structural Timeline</h2>
              <p className="text-xs text-slate-400">Orange marker lines represent your researched geopolitical/economic shock events.</p>
            </div>
            <span className="text-xs bg-amber-500/10 text-amber-400 border border-amber-500/20 px-2.5 py-1 rounded-full font-medium">
              Interactive
            </span>
          </div>

          <div className="h-96 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={prices} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
                <XAxis dataKey="date" stroke="#64748b" fontSize={12} tickLine={false} />
                <YAxis stroke="#64748b" fontSize={12} tickLine={false} domain={['auto', 'auto']} />
                <Tooltip
                  contentStyle={{ backgroundColor: '#0f172a', borderColor: '#334155', borderRadius: '8px' }}
                  labelClassName="text-white font-semibold text-xs"
                />
                
                {/* Draw the Change Point Line */}
                {model && (
                  <ReferenceLine
                    x={model.change_point.most_probable_date}
                    stroke="#e11d48"
                    strokeWidth={3}
                    strokeDasharray="4 4"
                    label={{ value: 'MCMC Break Point', fill: '#e11d48', position: 'top', fontSize: 11 }}
                  />
                )}

                {/* Draw Small Interactive Event Lines */}
                {events.map((e, idx) => (
                  <ReferenceLine
                    key={idx}
                    x={e.date}
                    stroke="#f59e0b"
                    strokeOpacity={0.4}
                    strokeWidth={1}
                  />
                ))}

                <Line type="monotone" dataKey="price" stroke="#38bdf8" strokeWidth={1.5} dot={false} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Side Event Inspector */}
        <div className="bg-slate-900 p-6 border border-slate-800 rounded-2xl flex flex-col justify-between">
          <div>
            <h2 className="text-lg font-bold text-white mb-1">Event Inspector</h2>
            <p className="text-xs text-slate-400 mb-6">Click on any compiled shock event to query historical market context.</p>
            
            <div className="space-y-2 overflow-y-auto max-h-[19rem] pr-1">
              {events.map((e, idx) => (
                <button
                  key={idx}
                  onClick={() => setSelectedEvent(e)}
                  className={`w-full text-left p-2.5 rounded-lg border transition-all text-xs ${
                    selectedEvent?.event === e.event
                      ? 'bg-amber-500/20 border-amber-500 text-amber-300'
                      : 'bg-slate-950 border-slate-800 hover:border-slate-700 text-slate-300'
                  }`}
                >
                  <div className="font-semibold truncate">{e.event}</div>
                  <div className="text-[10px] text-slate-500 mt-1">{e.date} • {e.category}</div>
                </button>
              ))}
            </div>
          </div>

          {selectedEvent ? (
            <div className="bg-slate-950 p-4 border border-slate-800 rounded-xl mt-4">
              <div className="flex items-center gap-1.5 text-xs font-semibold text-amber-400 mb-1">
                <Zap size={14} />
                {selectedEvent.category}
              </div>
              <h3 className="text-sm font-bold text-white mb-2">{selectedEvent.event}</h3>
              <p className="text-xs text-slate-400 leading-relaxed">{selectedEvent.context}</p>
            </div>
          ) : (
            <div className="text-center p-4 bg-slate-950/40 border border-dashed border-slate-800 rounded-xl mt-4">
              <p className="text-xs text-slate-500">Select an event from the list to view structural details.</p>
            </div>
          )}
        </div>
      </main>
    </div>
  );
}

export default App;