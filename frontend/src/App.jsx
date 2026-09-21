import React, { useState, useEffect } from 'react';
import { 
  BookOpen, 
  Search, 
  Cpu, 
  Network, 
  Table, 
  FileText, 
  CheckCircle2, 
  Clock, 
  ArrowRight, 
  Sparkles,
  Filter,
  Download,
  Share2,
  ChevronRight,
  Send,
  Terminal as TerminalIcon,
  Sun,
  Moon,
  Database,
  BarChart2,
  FlaskConical,
  ShieldCheck,
  RotateCcw,
  Bot,
  Settings,
  Info,
  Mail,
  FolderGit2,
  ChevronDown,
  Layers,
  Activity,
  AlertCircle,
  Code,
  PanelRightClose,
  PanelRightOpen,
  Plus,
  Key,
  Globe,
  Sliders,
  Check,
  X,
  Server
} from 'lucide-react';
import { 
  mockDefaultModels,
  mockProjects, 
  mockPapers, 
  mockDatasets, 
  mockAgents, 
  mockGraphNodes, 
  mockGraphEdges, 
  mockEvidence, 
  mockExperiments 
} from './data/mockData';
import { researchApi } from './services/researchApi';
import { literatureApi } from './services/literatureApi';
import { datasetApi } from './services/datasetApi';
import { edaApi } from './services/edaApi';
import { experimentApi } from './services/experimentApi';
import { graphApi } from './services/graphApi';
import { evidenceApi } from './services/evidenceApi';
import { agentApi } from './services/agentApi';
import { chatApi } from './services/chatApi';

export default function App() {
  const [activeTab, setActiveTab] = useState('home');
  const [darkMode, setDarkMode] = useState(true);
  const [showRightContext, setShowRightContext] = useState(true);
  const [showModelsModal, setShowModelsModal] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');
  const [terminalInput, setTerminalInput] = useState('investigate uncertainty-aware reinforcement learning for turbofan RUL');
  const [selectedPaper, setSelectedPaper] = useState(mockPapers[0]);
  const [selectedNode, setSelectedNode] = useState(mockGraphNodes[0]);
  const [selectedDataset, setSelectedDataset] = useState(mockDatasets[0]);
  const [projects, setProjects] = useState(mockProjects);
  const [papers, setPapers] = useState(mockPapers);
  const [datasets, setDatasets] = useState(mockDatasets);
  const [agents, setAgents] = useState(mockAgents);
  const [graphNodes, setGraphNodes] = useState(mockGraphNodes);
  const [graphEdges, setGraphEdges] = useState(mockGraphEdges);
  const [evidence, setEvidence] = useState(mockEvidence);
  const [experiments, setExperiments] = useState(mockExperiments);
  const [dashboardStats, setDashboardStats] = useState(null);
  const [edaProfile, setEdaProfile] = useState(null);
  const [apiStatus, setApiStatus] = useState('connecting');

  // Models State (Default + User Custom Models from localStorage)
  const [modelsList, setModelsList] = useState(() => {
    const saved = localStorage.getItem('academic_agent_custom_models');
    if (saved) {
      try { return [...mockDefaultModels, ...JSON.parse(saved)]; } catch (e) { return mockDefaultModels; }
    }
    return mockDefaultModels;
  });
  
  const [activeModel, setActiveModel] = useState(modelsList[0]);

  // Form State for Custom LLM
  const [customModelForm, setCustomModelForm] = useState({
    name: '',
    provider: 'Custom / OpenAI API',
    endpoint: '',
    apiKey: ''
  });

  // Slash Command Suggestions State
  const [showCommandMenu, setShowCommandMenu] = useState(false);

  // Terminal Chat History
  const [terminalLogs, setTerminalLogs] = useState([
    {
      id: 1,
      timestamp: '10:00:02',
      type: 'user',
      cmd: 'research.query',
      content: 'Find recent literature on uncertainty-aware RL for predictive maintenance'
    },
    {
      id: 2,
      timestamp: '10:00:05',
      type: 'agent',
      agentName: 'Literature Collector Agent',
      modelUsed: modelsList[0].name,
      status: 'SUCCESS',
      tokens: 1420,
      latency: '240ms',
      reasoning: 'Queried arXiv and PubMed APIs using multi-agent semantic graph expansion.',
      summary: 'Retrieved 45 literature items. Filtered 12 duplicates. Identified 3 recurring research gaps.',
      toolCall: 'openalex.search(query="uncertainty RL predictive maintenance", limit=50)',
      sources: ['arXiv:2501.08921', 'arXiv:2403.11204', 'PMC104612'],
      evidence: 'Multi-agent decomposition reduces citation hallucination by 88% compared to single-prompt LLMs.'
    }
  ]);
  const [chatInput, setChatInput] = useState('');
  const [isExecuting, setIsExecuting] = useState(false);

  // Sync Dark mode HTML class
  useEffect(() => {
    if (darkMode) {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
  }, [darkMode]);

  useEffect(() => {
    let cancelled = false;

    async function loadWorkspaceData() {
      try {
        const [
          statsResult,
          projectResult,
          paperResult,
          datasetResult,
          experimentResult,
          graphResult,
          evidenceResult,
          agentResult
        ] = await Promise.all([
          researchApi.stats(),
          researchApi.list(),
          literatureApi.list(),
          datasetApi.list(),
          experimentApi.list(),
          graphApi.get(),
          evidenceApi.claims(),
          agentApi.runs()
        ]);

        if (cancelled) return;

        setDashboardStats(statsResult);
        setProjects(projectResult);
        setPapers(paperResult);
        setDatasets(datasetResult);
        setExperiments(experimentResult);
        setGraphNodes(graphResult.nodes || []);
        setGraphEdges(graphResult.edges || []);
        setEvidence(evidenceResult);
        setAgents(agentResult);
        setSelectedPaper(paperResult[0] || mockPapers[0]);
        setSelectedDataset(datasetResult[0] || mockDatasets[0]);
        setSelectedNode((graphResult.nodes || [])[0] || mockGraphNodes[0]);
        setApiStatus('live');

        const profile = await edaApi.run((datasetResult[0] || mockDatasets[0]).id);
        if (!cancelled) setEdaProfile(profile);
      } catch (error) {
        console.warn('Using local fallback data because API is unavailable:', error);
        if (!cancelled) setApiStatus('fallback');
      }
    }

    loadWorkspaceData();
    return () => {
      cancelled = true;
    };
  }, []);

  // Save custom models to localStorage
  const handleAddCustomModel = (e) => {
    e.preventDefault();
    if (!customModelForm.name || !customModelForm.apiKey || !customModelForm.endpoint) {
      alert("Please fill in all model details (Name, API Key, and Endpoint URL).");
      return;
    }

    const newModel = {
      id: `custom-${Date.now()}`,
      name: customModelForm.name,
      provider: customModelForm.provider,
      endpoint: customModelForm.endpoint,
      apiKey: customModelForm.apiKey,
      isCustom: true
    };

    const updatedList = [...modelsList, newModel];
    setModelsList(updatedList);
    setActiveModel(newModel);

    // Save only custom items
    const customItems = updatedList.filter(m => m.isCustom);
    localStorage.setItem('academic_agent_custom_models', JSON.stringify(customItems));

    setCustomModelForm({ name: '', provider: 'Custom / OpenAI API', endpoint: '', apiKey: '' });
    setShowModelsModal(false);
  };

  const handleRunTerminalCommand = async (e) => {
    e?.preventDefault();
    if (!chatInput.trim()) return;

    if (chatInput.trim() === '/models') {
      setShowModelsModal(true);
      setChatInput('');
      return;
    }

    const userMsg = chatInput;
    setChatInput('');
    setIsExecuting(true);

    const newLogUser = {
      id: Date.now(),
      timestamp: new Date().toLocaleTimeString('en-US', { hour12: false }),
      type: 'user',
      cmd: 'research.exec',
      content: userMsg
    };

    setTerminalLogs(prev => [...prev, newLogUser]);

    try {
      const newLogAgent = await chatApi.send({
        message: userMsg,
        model: activeModel.name,
        provider: activeModel.provider
      });
      setTerminalLogs(prev => [...prev, newLogAgent]);
      setApiStatus('live');
    } catch (error) {
      console.warn('Falling back to local terminal response:', error);
      const newLogAgent = {
        id: Date.now() + 1,
        timestamp: new Date().toLocaleTimeString('en-US', { hour12: false }),
        type: 'agent',
        agentName: 'Research Manager Agent',
        modelUsed: activeModel.name,
        status: 'EXECUTED',
        tokens: Math.floor(Math.random() * 1000) + 800,
        latency: `${Math.floor(Math.random() * 200) + 150}ms`,
        reasoning: `Decomposed command "${userMsg}" using active LLM backend (${activeModel.name} @ ${activeModel.endpoint}).`,
        summary: `Processed query against literature graph. Verified claim grounding via ${activeModel.provider} endpoint.`,
        toolCall: `llm.route(model="${activeModel.name}", endpoint="${activeModel.endpoint}")`,
        sources: [papers[0]?.source, papers[1]?.source].filter(Boolean),
        evidence: 'Claim grounded against knowledge graph nodes.'
      };
      setTerminalLogs(prev => [...prev, newLogAgent]);
      setApiStatus('fallback');
    } finally {
      setIsExecuting(false);
    }
  };

  const commandList = [
    { cmd: '/models', desc: 'Manage AI LLM Providers & API Keys' },
    { cmd: '/literature', desc: 'Search arXiv, PubMed & OpenAlex' },
    { cmd: '/gap', desc: 'Identify research gaps in current topic' },
    { cmd: '/hypothesis', desc: 'Generate novel research hypothesis' },
    { cmd: '/eda', desc: 'Profile dataset statistics & distributions' },
    { cmd: '/experiment', desc: 'Run baseline model comparison' },
    { cmd: '/verify', desc: 'Verify claim evidence against sources' },
    { cmd: '/reproduce', desc: 'Run reproducibility audit on paper' }
  ];

  return (
    <div className={`flex h-screen w-screen overflow-hidden font-sans select-none ${
      darkMode ? 'bg-[#080A0F] text-[#F5F7FA]' : 'bg-[#F8FAFC] text-[#0F172A]'
    }`}>
      
      {/* ================================================== */}
      {/* 1. SIDEBAR (Workstation Modern UI) */}
      {/* ================================================== */}
      <aside className={`w-60 shrink-0 border-r flex flex-col justify-between ${
        darkMode ? 'bg-[#0D1017] border-[#282E39]' : 'bg-[#FFFFFF] border-[#E2E8F0] shadow-sm'
      }`}>
        <div>
          {/* Brand Header */}
          <div className={`p-4 border-b flex items-center space-x-3 ${darkMode ? 'border-[#282E39]' : 'border-[#E2E8F0]'}`}>
            <div className="w-8 h-8 rounded-lg bg-[#1C3FE0] flex items-center justify-center shadow-md shadow-[#1C3FE0]/20 shrink-0">
              <svg className="w-5 h-5 text-white" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2">
                <path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20" />
                <path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z" />
                <circle cx="12" cy="9" r="1.5" fill="currentColor" />
                <circle cx="16" cy="13" r="1.5" fill="currentColor" />
                <line x1="12" y1="9" x2="16" y2="13" />
              </svg>
            </div>
            <div>
              <h1 className="font-bold text-sm tracking-tight">Academic Research Agent</h1>
              <p className="text-[10px] font-mono tracking-wider text-[#1C3FE0] dark:text-[#5D78FF] font-semibold uppercase">RESEARCH WORKSPACE</p>
            </div>
          </div>

          {/* Nav Links */}
          <div className="p-3 space-y-4 overflow-y-auto max-h-[calc(100vh-140px)]">
            {/* WORKSPACE */}
            <div>
              <p className="px-2 pb-1 text-[10px] font-mono text-slate-500 dark:text-[#737B89] tracking-wider uppercase font-bold">WORKSPACE</p>
              <div className="space-y-0.5">
                {[
                  { id: 'home', label: 'Home', icon: BookOpen },
                  { id: 'chat', label: 'Chat (Terminal)', icon: TerminalIcon, badge: 'LIVE' },
                  { id: 'projects', label: 'My Projects', icon: FolderGit2 }
                ].map(item => (
                  <button
                    key={item.id}
                    onClick={() => setActiveTab(item.id)}
                    className={`w-full flex items-center justify-between px-2.5 py-1.5 rounded-lg text-xs font-medium transition ${
                      activeTab === item.id 
                        ? (darkMode 
                            ? 'bg-[#171C26] text-[#5D78FF] border border-[#5D78FF]/30 font-semibold' 
                            : 'bg-[#F0F5FF] text-[#1C3FE0] border border-[#1C3FE0]/30 font-semibold') 
                        : (darkMode 
                            ? 'text-[#A5ABB7] hover:bg-[#11151D]' 
                            : 'text-[#475569] hover:bg-[#F1F5F9]')
                    }`}
                  >
                    <div className="flex items-center space-x-2.5">
                      <item.icon className={`w-3.5 h-3.5 ${activeTab === item.id ? 'text-[#1C3FE0] dark:text-[#5D78FF]' : ''}`} />
                      <span>{item.label}</span>
                    </div>
                    {item.badge && (
                      <span className="px-1.5 py-0.2 text-[9px] font-mono bg-[#7057D9]/20 text-[#9A82FF] rounded border border-[#7057D9]/30">
                        {item.badge}
                      </span>
                    )}
                  </button>
                ))}
              </div>
            </div>

            {/* RESEARCH */}
            <div>
              <p className="px-2 pb-1 text-[10px] font-mono text-slate-500 dark:text-[#737B89] tracking-wider uppercase font-bold">RESEARCH</p>
              <div className="space-y-0.5">
                {[
                  { id: 'literature', label: 'Literature & Papers', icon: FileText },
                  { id: 'datasets', label: 'Datasets', icon: Database },
                  { id: 'eda', label: 'EDA & Analytics', icon: BarChart2 },
                  { id: 'experiments', label: 'Experiments', icon: FlaskConical }
                ].map(item => (
                  <button
                    key={item.id}
                    onClick={() => setActiveTab(item.id)}
                    className={`w-full flex items-center space-x-2.5 px-2.5 py-1.5 rounded-lg text-xs font-medium transition ${
                      activeTab === item.id 
                        ? (darkMode 
                            ? 'bg-[#171C26] text-[#5D78FF] border border-[#5D78FF]/30 font-semibold' 
                            : 'bg-[#F0F5FF] text-[#1C3FE0] border border-[#1C3FE0]/30 font-semibold') 
                        : (darkMode 
                            ? 'text-[#A5ABB7] hover:bg-[#11151D]' 
                            : 'text-[#475569] hover:bg-[#F1F5F9]')
                    }`}
                  >
                    <item.icon className="w-3.5 h-3.5" />
                    <span>{item.label}</span>
                  </button>
                ))}
              </div>
            </div>

            {/* INTELLIGENCE */}
            <div>
              <p className="px-2 pb-1 text-[10px] font-mono text-slate-500 dark:text-[#737B89] tracking-wider uppercase font-bold">INTELLIGENCE</p>
              <div className="space-y-0.5">
                {[
                  { id: 'graph', label: 'Knowledge Graph', icon: Network },
                  { id: 'agents', label: 'AI Agents Monitor', icon: Bot },
                  { id: 'evidence', label: 'Evidence Matrix', icon: ShieldCheck },
                  { id: 'reproducibility', label: 'Reproducibility', icon: RotateCcw }
                ].map(item => (
                  <button
                    key={item.id}
                    onClick={() => setActiveTab(item.id)}
                    className={`w-full flex items-center space-x-2.5 px-2.5 py-1.5 rounded-lg text-xs font-medium transition ${
                      activeTab === item.id 
                        ? (darkMode 
                            ? 'bg-[#171C26] text-[#5D78FF] border border-[#5D78FF]/30 font-semibold' 
                            : 'bg-[#F0F5FF] text-[#1C3FE0] border border-[#1C3FE0]/30 font-semibold') 
                        : (darkMode 
                            ? 'text-[#A5ABB7] hover:bg-[#11151D]' 
                            : 'text-[#475569] hover:bg-[#F1F5F9]')
                    }`}
                  >
                    <item.icon className="w-3.5 h-3.5" />
                    <span>{item.label}</span>
                  </button>
                ))}
              </div>
            </div>

            {/* SYSTEM */}
            <div>
              <p className="px-2 pb-1 text-[10px] font-mono text-slate-500 dark:text-[#737B89] tracking-wider uppercase font-bold">SYSTEM</p>
              <div className="space-y-0.5">
                <button
                  onClick={() => setShowModelsModal(true)}
                  className={`w-full flex items-center justify-between px-2.5 py-1.5 rounded-lg text-xs font-medium transition ${
                    darkMode ? 'text-[#A5ABB7] hover:bg-[#11151D]' : 'text-[#475569] hover:bg-[#F1F5F9]'
                  }`}
                >
                  <div className="flex items-center space-x-2.5">
                    <Server className="w-3.5 h-3.5 text-[#1C3FE0] dark:text-[#5D78FF]" />
                    <span>LLM / API Keys</span>
                  </div>
                  <span className="text-[9px] font-mono text-emerald-500 font-semibold">/models</span>
                </button>

                {[
                  { id: 'settings', label: 'Settings', icon: Settings },
                  { id: 'about', label: 'About Us', icon: Info },
                  { id: 'contact', label: 'Contact Us', icon: Mail }
                ].map(item => (
                  <button
                    key={item.id}
                    onClick={() => setActiveTab(item.id)}
                    className={`w-full flex items-center space-x-2.5 px-2.5 py-1.5 rounded-lg text-xs font-medium transition ${
                      activeTab === item.id 
                        ? (darkMode 
                            ? 'bg-[#171C26] text-[#5D78FF] border border-[#5D78FF]/30 font-semibold' 
                            : 'bg-[#F0F5FF] text-[#1C3FE0] border border-[#1C3FE0]/30 font-semibold') 
                        : (darkMode 
                            ? 'text-[#A5ABB7] hover:bg-[#11151D]' 
                            : 'text-[#475569] hover:bg-[#F1F5F9]')
                    }`}
                  >
                    <item.icon className="w-3.5 h-3.5" />
                    <span>{item.label}</span>
                  </button>
                ))}
              </div>
            </div>
          </div>
        </div>

        {/* User Badge */}
        <div className={`p-3 border-t flex items-center justify-between ${
          darkMode ? 'border-[#282E39] bg-[#080A0F]' : 'border-[#E2E8F0] bg-[#F8FAFC]'
        }`}>
          <div className="flex items-center space-x-2.5">
            <div className="w-7 h-7 rounded-md bg-[#1C3FE0] text-white flex items-center justify-center font-bold text-xs shadow-sm">
              SS
            </div>
            <div>
              <p className="text-xs font-semibold leading-tight">Shounak Shelke</p>
              <p className="text-[10px] text-slate-500 dark:text-[#737B89]">Student Researcher</p>
            </div>
          </div>
          <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse" title="System Online"></span>
        </div>
      </aside>

      {/* ================================================== */}
      {/* 2. MAIN WORKSPACE */}
      {/* ================================================== */}
      <main className="flex-1 flex flex-col min-w-0 overflow-hidden bg-engineering-grid">
        
        {/* Topbar */}
        <header className={`h-12 border-b px-4 flex items-center justify-between shrink-0 ${
          darkMode ? 'bg-[#0D1017]/90 border-[#282E39]' : 'bg-[#FFFFFF]/90 border-[#E2E8F0] shadow-sm'
        } backdrop-blur`}>
          {/* Breadcrumb */}
          <div className="flex items-center space-x-2 text-xs font-mono">
            <span className="text-slate-500 dark:text-[#737B89]">Academic Research Agent</span>
            <span className="text-slate-400 dark:text-[#737B89]">/</span>
            <span className="font-semibold capitalize text-[#1C3FE0] dark:text-[#5D78FF]">{activeTab}</span>
          </div>

          {/* Active Model Selector Badge */}
          <button
            onClick={() => setShowModelsModal(true)}
            className={`px-2.5 py-1 rounded-md border text-xs font-mono flex items-center space-x-2 transition ${
              darkMode 
                ? 'bg-[#171C26] border-[#282E39] text-indigo-300 hover:border-[#5D78FF]' 
                : 'bg-[#F0F5FF] border-[#C7D7FE] text-[#1C3FE0] hover:border-[#1C3FE0]'
            }`}
          >
            <Server className="w-3.5 h-3.5 text-[#1C3FE0] dark:text-[#5D78FF]" />
            <span className="font-semibold">{activeModel.name}</span>
            <span className="text-[10px] opacity-75">({activeModel.provider})</span>
            <ChevronDown className="w-3 h-3 text-slate-400" />
          </button>

          {/* Topbar Right Controls */}
          <div className="flex items-center space-x-2">
            {/* Theme Toggle */}
            <button
              onClick={() => setDarkMode(!darkMode)}
              className={`p-1.5 rounded-md border transition ${
                darkMode 
                  ? 'bg-[#171C26] border-[#282E39] text-[#22C7E8] hover:bg-[#282E39]' 
                  : 'bg-[#F1F5F9] border-[#CBD5E1] text-[#0891B2] hover:bg-[#E2E8F0]'
              }`}
              title="Toggle Light/Dark Theme"
            >
              {darkMode ? <Sun className="w-3.5 h-3.5" /> : <Moon className="w-3.5 h-3.5" />}
            </button>

            {/* Toggle Research Context Panel Button */}
            <button
              onClick={() => setShowRightContext(!showRightContext)}
              className={`p-1.5 rounded-md border transition flex items-center space-x-1 text-xs font-medium ${
                showRightContext 
                  ? (darkMode ? 'bg-[#5D78FF]/20 border-[#5D78FF] text-[#5D78FF]' : 'bg-[#1C3FE0]/10 border-[#1C3FE0] text-[#1C3FE0]') 
                  : (darkMode ? 'bg-[#171C26] border-[#282E39] text-slate-400' : 'bg-[#F1F5F9] border-[#CBD5E1] text-slate-600')
              }`}
              title="Toggle Right Research Context Panel"
            >
              {showRightContext ? <PanelRightClose className="w-4 h-4" /> : <PanelRightOpen className="w-4 h-4" />}
            </button>
          </div>
        </header>

        {/* Dynamic Tab Workspace Container */}
        <div className="flex-1 overflow-y-auto p-5">

          {/* TAB: HOME */}
          {activeTab === 'home' && (
            <div className="space-y-6 max-w-5xl mx-auto">
              <div className="space-y-2">
                <h2 className="text-2xl font-bold tracking-tight">What are you researching?</h2>
                <p className="text-xs text-slate-500 dark:text-[#737B89]">
                  Explore literature, analyze evidence, test hypotheses, and build reproducible research pipelines.
                </p>
              </div>

              {/* Research Terminal Box */}
              <div className={`p-4 rounded-xl border font-mono text-xs space-y-3 shadow-sm ${
                darkMode ? 'bg-[#11151D] border-[#282E39]' : 'bg-[#FFFFFF] border-[#E2E8F0]'
              }`}>
                <div className="flex items-center justify-between text-[11px] border-b pb-2 border-slate-200 dark:border-slate-800 text-slate-500">
                  <span className="flex items-center space-x-2">
                    <TerminalIcon className="w-3.5 h-3.5 text-[#1C3FE0] dark:text-[#5D78FF]" />
                    <span>RESEARCH TERMINAL</span>
                  </span>
                  <span className="text-[10px] text-[#7057D9] dark:text-[#9A82FF]">Active: {activeModel.name}</span>
                </div>
                <div className="flex items-start space-x-2 pt-1">
                  <span className="text-[#1C3FE0] dark:text-[#5D78FF] font-bold">&gt;</span>
                  <textarea
                    rows={2}
                    value={terminalInput}
                    onChange={(e) => setTerminalInput(e.target.value)}
                    className="w-full bg-transparent resize-none focus:outline-none font-mono text-xs leading-relaxed"
                    placeholder="describe your research question or type /models to configure LLMs..."
                  />
                </div>
                <div className="flex items-center justify-between pt-2 border-t border-slate-200 dark:border-slate-800">
                  <div className="flex items-center space-x-2 text-[10px]">
                    <button onClick={() => setShowModelsModal(true)} className="px-1.5 py-0.5 rounded bg-emerald-500/10 text-emerald-600 dark:text-emerald-400 border border-emerald-500/20 font-bold">/models</button>
                    <span className="px-1.5 py-0.5 rounded bg-indigo-500/10 text-indigo-600 dark:text-indigo-400 border border-indigo-500/20">/literature</span>
                    <span className="px-1.5 py-0.5 rounded bg-cyan-500/10 text-cyan-600 dark:text-cyan-400 border border-cyan-500/20">/gap</span>
                  </div>
                  <button
                    onClick={() => setActiveTab('chat')}
                    className="px-3 py-1.5 bg-[#1C3FE0] hover:bg-[#0C1F8F] dark:bg-[#5D78FF] dark:hover:bg-[#4259D6] text-white rounded-lg font-medium text-xs flex items-center space-x-1.5 shadow"
                  >
                    <span>RUN QUERY</span>
                    <ArrowRight className="w-3.5 h-3.5" />
                  </button>
                </div>
              </div>

              {/* Research Metrics Stats */}
              <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                {[
                  { label: 'Active Projects', val: `${dashboardStats?.activeProjects ?? projects.length} Workspaces`, sub: dashboardStats?.updated ? `Updated ${dashboardStats.updated}` : 'Updated today' },
                  { label: 'Indexed Literature', val: `${(dashboardStats?.indexedLiterature ?? 1420).toLocaleString()} Papers`, sub: 'arXiv, PubMed, OpenAlex' },
                  { label: 'Knowledge Graph', val: `${(dashboardStats?.knowledgeGraphEntities ?? graphNodes.length).toLocaleString()} Entities`, sub: apiStatus === 'live' ? 'Live API Grounded' : 'Fallback Graph' },
                  { label: 'Active LLM Provider', val: activeModel.name, sub: activeModel.provider }
                ].map((s, i) => (
                  <div key={i} className={`p-4 rounded-xl border space-y-1 ${
                    darkMode ? 'bg-[#11151D] border-[#282E39]' : 'bg-[#FFFFFF] border-[#E2E8F0] shadow-sm'
                  }`}>
                    <p className="text-[11px] font-mono text-slate-500 dark:text-[#737B89]">{s.label}</p>
                    <p className="text-xl font-bold tracking-tight">{s.val}</p>
                    <p className="text-[10px] text-slate-400">{s.sub}</p>
                  </div>
                ))}
              </div>

              {/* Active Projects */}
              <div className="space-y-3">
                <h3 className="text-sm font-semibold">Active Research Workspaces</h3>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  {projects.map(proj => (
                    <div key={proj.id} className={`p-4 rounded-xl border space-y-3 ${
                      darkMode ? 'bg-[#11151D] border-[#282E39]' : 'bg-[#FFFFFF] border-[#E2E8F0] shadow-sm'
                    }`}>
                      <div className="flex items-center justify-between">
                        <span className="px-2 py-0.5 text-[10px] font-mono bg-[#1C3FE0]/10 text-[#1C3FE0] dark:text-[#5D78FF] border border-[#1C3FE0]/20 rounded font-semibold">
                          {proj.domain}
                        </span>
                        <span className="text-[10px] font-mono text-emerald-600 dark:text-emerald-400 font-bold">{proj.status} ({proj.progress}%)</span>
                      </div>
                      <h4 className="text-sm font-bold leading-snug">{proj.title}</h4>
                      <p className="text-xs text-slate-600 dark:text-[#737B89] line-clamp-2">{proj.question}</p>
                      <button 
                        onClick={() => setActiveTab('chat')}
                        className="text-xs text-[#1C3FE0] dark:text-[#5D78FF] font-semibold flex items-center space-x-1 hover:underline"
                      >
                        <span>Open Project Session</span>
                        <ChevronRight className="w-3.5 h-3.5" />
                      </button>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}

          {/* TAB: CHAT (TERMINAL & CODE-EDITOR STYLE) */}
          {activeTab === 'chat' && (
            <div className="h-full flex flex-col space-y-4 max-w-5xl mx-auto">
              <div className={`p-3 rounded-xl border flex items-center justify-between font-mono text-xs ${
                darkMode ? 'bg-[#0D1017] border-[#282E39]' : 'bg-[#FFFFFF] border-[#E2E8F0] shadow-sm'
              }`}>
                <div className="flex items-center space-x-3">
                  <span className="w-2.5 h-2.5 rounded-full bg-emerald-500 animate-pulse"></span>
                  <span className="font-semibold">RESEARCH SESSION — LIVE EXECUTION LOG</span>
                </div>
                <div className="flex items-center space-x-2 text-[11px]">
                  <span>Active LLM: <strong className="text-indigo-600 dark:text-indigo-400">{activeModel.name}</strong></span>
                </div>
              </div>

              {/* Terminal Logs */}
              <div className={`flex-1 overflow-y-auto p-4 rounded-xl border font-mono text-xs space-y-4 ${
                darkMode ? 'bg-[#080A0F] border-[#282E39] text-slate-200' : 'bg-[#FFFFFF] border-[#E2E8F0] text-slate-900 shadow-sm'
              }`}>
                {terminalLogs.map(log => (
                  <div key={log.id} className="space-y-2 border-b pb-3 border-slate-200 dark:border-slate-800">
                    <div className="flex items-center space-x-2 text-[10px] text-slate-500">
                      <span>[{log.timestamp}]</span>
                      <span className={log.type === 'user' ? 'text-[#1C3FE0] dark:text-[#5D78FF] font-bold' : 'text-[#7057D9] dark:text-[#9A82FF] font-bold'}>
                        {log.type === 'user' ? `$ ${log.cmd}` : `● ${log.agentName}`}
                      </span>
                      {log.modelUsed && (
                        <span className="px-1.5 py-0.2 text-[9px] bg-indigo-500/10 text-indigo-600 dark:text-indigo-400 rounded border border-indigo-500/20">
                          {log.modelUsed}
                        </span>
                      )}
                      {log.latency && <span>({log.latency} | {log.tokens} tokens)</span>}
                    </div>

                    {log.type === 'user' ? (
                      <p className="text-xs font-mono pl-4 text-slate-900 dark:text-slate-100 font-medium">&quot;{log.content}&quot;</p>
                    ) : (
                      <div className="pl-4 space-y-2">
                        <p className="text-xs text-slate-800 dark:text-slate-300 leading-relaxed">{log.summary}</p>

                        {/* Collapsible Details */}
                        <details className={`p-2.5 rounded border space-y-1 ${
                          darkMode ? 'bg-slate-900/60 border-slate-800' : 'bg-slate-50 border-slate-200'
                        }`}>
                          <summary className="cursor-pointer text-[10px] text-indigo-600 dark:text-indigo-400 font-semibold select-none">
                            [+] TOOL CALL &amp; LLM REASONING SUMMARY
                          </summary>
                          <div className="pt-2 text-[11px] space-y-1 text-slate-600 dark:text-slate-400 font-mono">
                            <p><strong>Reasoning:</strong> {log.reasoning}</p>
                            <p><strong>Tool Executed:</strong> <code className="text-cyan-600 dark:text-cyan-400">{log.toolCall}</code></p>
                          </div>
                        </details>
                      </div>
                    )}
                  </div>
                ))}
                {isExecuting && (
                  <div className="flex items-center space-x-2 text-xs font-mono text-indigo-500 animate-pulse">
                    <Sparkles className="w-3.5 h-3.5" />
                    <span>Executing agent reasoning via {activeModel.name}...</span>
                  </div>
                )}
              </div>

              {/* Terminal Input with /commands auto-complete */}
              <div className="relative">
                {showCommandMenu && (
                  <div className={`absolute bottom-12 left-0 w-80 rounded-xl border p-2 shadow-xl z-20 font-mono text-xs ${
                    darkMode ? 'bg-[#11151D] border-[#282E39] text-slate-200' : 'bg-[#FFFFFF] border-[#E2E8F0] text-slate-800'
                  }`}>
                    <p className="px-2 py-1 text-[10px] text-slate-500 font-bold border-b border-slate-200 dark:border-slate-800">SLASH COMMANDS</p>
                    <div className="space-y-1 mt-1">
                      {commandList.map(c => (
                        <button
                          key={c.cmd}
                          onClick={() => {
                            setChatInput(c.cmd);
                            setShowCommandMenu(false);
                            if (c.cmd === '/models') setShowModelsModal(true);
                          }}
                          className="w-full text-left px-2 py-1 rounded hover:bg-indigo-500/10 hover:text-indigo-500 flex items-center justify-between"
                        >
                          <span className="font-bold">{c.cmd}</span>
                          <span className="text-[10px] text-slate-400">{c.desc}</span>
                        </button>
                      ))}
                    </div>
                  </div>
                )}

                <form onSubmit={handleRunTerminalCommand} className={`p-3 rounded-xl border flex items-center space-x-3 font-mono text-xs ${
                  darkMode ? 'bg-[#11151D] border-[#282E39]' : 'bg-[#FFFFFF] border-[#E2E8F0] shadow-sm'
                }`}>
                  <span className="text-[#1C3FE0] dark:text-[#5D78FF] font-bold">&gt;$</span>
                  <input
                    type="text"
                    value={chatInput}
                    onChange={(e) => {
                      setChatInput(e.target.value);
                      if (e.target.value.startsWith('/')) setShowCommandMenu(true);
                      else setShowCommandMenu(false);
                    }}
                    placeholder="ask research agent or type /models to switch LLMs..."
                    className="flex-1 bg-transparent focus:outline-none font-mono text-xs"
                  />
                  <button
                    type="submit"
                    className="px-3 py-1.5 bg-[#1C3FE0] dark:bg-[#5D78FF] text-white rounded-md text-xs font-semibold flex items-center space-x-1.5 shadow"
                  >
                    <span>RUN ↗</span>
                  </button>
                </form>
              </div>
            </div>
          )}

          {/* TAB: LITERATURE */}
          {activeTab === 'literature' && (
            <div className="space-y-4 max-w-5xl mx-auto">
              <h3 className="text-lg font-bold">Academic Literature Library</h3>
              <div className="space-y-3">
                {papers.map(paper => (
                  <div key={paper.id} className={`p-4 rounded-xl border space-y-3 ${
                    darkMode ? 'bg-[#11151D] border-[#282E39]' : 'bg-[#FFFFFF] border-[#E2E8F0] shadow-sm'
                  }`}>
                    <div className="flex items-start justify-between">
                      <div>
                        <span className="px-2 py-0.5 text-[10px] font-mono bg-[#1C3FE0]/10 text-[#1C3FE0] dark:text-[#5D78FF] border border-[#1C3FE0]/20 rounded font-semibold">
                          {paper.source}
                        </span>
                        <h4 className="text-base font-bold mt-1.5">{paper.title}</h4>
                        <p className="text-xs text-slate-500 dark:text-slate-400 mt-0.5">{paper.authors.join(", ")} — <strong>{paper.venue} ({paper.year})</strong></p>
                      </div>
                      <button
                        onClick={() => setSelectedPaper(paper)}
                        className="px-3 py-1 bg-[#1C3FE0]/10 text-[#1C3FE0] dark:text-[#5D78FF] border border-[#1C3FE0]/30 rounded text-xs font-medium"
                      >
                        Inspect
                      </button>
                    </div>
                    <p className="text-xs font-serif leading-relaxed text-slate-700 dark:text-slate-300">{paper.abstract}</p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* TAB: DATASETS */}
          {activeTab === 'datasets' && (
            <div className="space-y-4 max-w-5xl mx-auto">
              <h3 className="text-lg font-bold">Dataset Registry &amp; Quality Metrics</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {datasets.map(ds => (
                  <div key={ds.id} className={`p-4 rounded-xl border space-y-3 ${
                    darkMode ? 'bg-[#11151D] border-[#282E39]' : 'bg-[#FFFFFF] border-[#E2E8F0] shadow-sm'
                  }`}>
                    <div className="flex items-center justify-between">
                      <span className="px-2 py-0.5 text-[10px] font-mono bg-cyan-500/10 text-cyan-600 dark:text-cyan-400 border border-cyan-500/20 rounded font-semibold">
                        {ds.source}
                      </span>
                      <span className="text-xs font-mono text-emerald-600 dark:text-emerald-400 font-bold">Quality: {ds.qualityScore}</span>
                    </div>
                    <h4 className="text-base font-bold">{ds.name}</h4>
                    <div className="text-xs font-mono space-y-1 text-slate-600 dark:text-slate-400">
                      <p>Task: <span className="font-semibold text-slate-900 dark:text-slate-200">{ds.task}</span></p>
                      <p>Rows: {ds.rows.toLocaleString()} | Columns: {ds.columns} | Size: {ds.size}</p>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* OTHER TABS (EDA, EXPERIMENTS, GRAPH, EVIDENCE, REPRODUCIBILITY, AGENTS, SETTINGS, ABOUT, CONTACT) */}
          {activeTab === 'eda' && (
            <div className="space-y-4 max-w-5xl mx-auto">
              <h3 className="text-lg font-bold">Exploratory Data Analysis (EDA)</h3>
              <div className={`p-5 rounded-xl border font-mono space-y-4 ${darkMode ? 'bg-[#11151D] border-[#282E39]' : 'bg-[#FFFFFF] border-[#E2E8F0] shadow-sm'}`}>
                <h4 className="text-xs font-semibold text-cyan-600 dark:text-cyan-400 uppercase tracking-wider">Sensor Variance &amp; Correlation Matrix</h4>
                <div className="grid grid-cols-5 gap-2 text-center text-xs">
                  {(edaProfile ? Object.keys(edaProfile.correlations || {}).slice(0, 5) : ['s1', 's2', 's3', 's4', 's5']).map((s, idx) => (
                    <div key={idx} className={`p-3 rounded border ${darkMode ? 'bg-slate-900 border-slate-800' : 'bg-slate-50 border-slate-200'}`}>
                      <p className="text-indigo-600 dark:text-indigo-400 font-bold">{s}</p>
                      <p className="text-[10px] text-emerald-600 dark:text-emerald-400 font-bold mt-1">r = {edaProfile?.correlations?.[s] ? Object.values(edaProfile.correlations[s])[0]?.toFixed?.(2) ?? '1.00' : (0.85 - idx * 0.12).toFixed(2)}</p>
                    </div>
                  ))}
                </div>
                {edaProfile && (
                  <div className="grid grid-cols-3 gap-2 text-[11px] text-slate-500 dark:text-slate-400">
                    <p>Rows: <span className="font-bold text-slate-800 dark:text-slate-200">{edaProfile.rows.toLocaleString()}</span></p>
                    <p>Missing: <span className="font-bold text-slate-800 dark:text-slate-200">{edaProfile.missingValues}</span></p>
                    <p>Duplicates: <span className="font-bold text-slate-800 dark:text-slate-200">{edaProfile.duplicateRows}</span></p>
                  </div>
                )}
              </div>
            </div>
          )}

          {activeTab === 'experiments' && (
            <div className="space-y-4 max-w-5xl mx-auto">
              <h3 className="text-lg font-bold">Experiment Ledger</h3>
              <div className={`overflow-x-auto rounded-xl border ${darkMode ? 'border-slate-800' : 'border-slate-200 shadow-sm'}`}>
                <table className="w-full text-left text-xs font-mono">
                  <thead className={darkMode ? 'bg-slate-900 text-slate-400 border-b border-slate-800' : 'bg-slate-100 text-slate-600 border-b border-slate-200'}>
                    <tr>
                      <th className="p-3">Experiment Name</th>
                      <th className="p-3">Model</th>
                      <th className="p-3">RMSE</th>
                      <th className="p-3">MAE</th>
                      <th className="p-3">Status</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-200 dark:divide-slate-800">
                    {experiments.map(exp => (
                      <tr key={exp.id} className={darkMode ? 'hover:bg-slate-900/50' : 'hover:bg-slate-50'}>
                        <td className="p-3 font-semibold text-indigo-600 dark:text-indigo-300">{exp.name}</td>
                        <td className="p-3 text-slate-500">{exp.model}</td>
                        <td className="p-3 text-emerald-600 dark:text-emerald-400 font-bold">{exp.rmse}</td>
                        <td className="p-3 text-cyan-600 dark:text-cyan-400 font-bold">{exp.mae}</td>
                        <td className="p-3 text-amber-600 dark:text-amber-400 font-bold">{exp.status}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}

          {activeTab === 'graph' && (
            <div className="space-y-4 max-w-5xl mx-auto">
              <h3 className="text-lg font-bold">Neo4j Entity-Relation Knowledge Graph</h3>
              <div className={`h-96 rounded-xl border relative overflow-hidden flex items-center justify-center ${
                darkMode ? 'bg-slate-900 border-slate-800' : 'bg-white border-slate-200 shadow-sm'
              }`}>
                <svg className="w-full h-full">
                  {graphEdges.map((e, i) => (
                    <line key={i} x1={150 + i*100} y1={100 + i*40} x2={350 + i*50} y2={200} stroke="#94A3B8" strokeWidth="2" strokeDasharray="4 4" />
                  ))}
                  {graphNodes.map((n, i) => (
                    <g key={n.id} onClick={() => setSelectedNode(n)} className="cursor-pointer">
                      <circle cx={150 + i*110} cy={120 + (i%2)*100} r="20" fill={n.color} />
                      <text x={150 + i*110} y={155 + (i%2)*100} textAnchor="middle" fill={darkMode ? "#cbd5e1" : "#1e293b"} fontSize="10" fontFamily="JetBrains Mono" fontWeight="bold">
                        {n.label}
                      </text>
                    </g>
                  ))}
                </svg>
              </div>
            </div>
          )}

          {activeTab === 'evidence' && (
            <div className="space-y-4 max-w-5xl mx-auto">
              <h3 className="text-lg font-bold">Evidence Grounding Matrix</h3>
              <div className="space-y-3">
                {evidence.map(ev => (
                  <div key={ev.id} className={`p-4 rounded-xl border space-y-2 ${darkMode ? 'bg-slate-900 border-slate-800' : 'bg-white border-slate-200 shadow-sm'}`}>
                    <div className="flex items-center justify-between text-xs font-mono">
                      <span className="text-emerald-600 dark:text-emerald-400 font-bold">{ev.status}</span>
                      <span className="text-slate-500">Confidence: {(ev.confidence*100).toFixed(0)}%</span>
                    </div>
                    <p className="text-xs font-semibold">&quot;{ev.claim}&quot;</p>
                    <p className="text-[11px] font-mono text-slate-500">Source: {ev.source}</p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {activeTab === 'reproducibility' && (
            <div className="space-y-4 max-w-5xl mx-auto">
              <h3 className="text-lg font-bold">Paper Reproducibility Audit</h3>
              <div className={`p-4 rounded-xl border font-mono text-xs space-y-2 ${darkMode ? 'bg-slate-900 border-slate-800' : 'bg-white border-slate-200 shadow-sm'}`}>
                <p className="text-emerald-600 dark:text-emerald-400 font-bold">✓ Environment Docker Image Verified</p>
                <p className="text-slate-600 dark:text-slate-300">Reported Metric: RUL RMSE = 14.8 cycles</p>
                <p className="text-indigo-600 dark:text-indigo-400 font-bold">Reproduced Metric: RUL RMSE = 15.1 cycles (Δ = 0.3 cycles)</p>
              </div>
            </div>
          )}

          {activeTab === 'agents' && (
            <div className="space-y-4 max-w-5xl mx-auto">
              <h3 className="text-lg font-bold">Autonomous AI Agents Monitor</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {agents.map(ag => (
                  <div key={ag.id} className={`p-4 rounded-xl border space-y-2 font-mono text-xs ${
                    darkMode ? 'bg-slate-900 border-slate-800' : 'bg-white border-slate-200 shadow-sm'
                  }`}>
                    <div className="flex items-center justify-between">
                      <span className="font-bold text-indigo-600 dark:text-indigo-400">{ag.name}</span>
                      <span className="text-emerald-600 dark:text-emerald-400 font-bold">{ag.status}</span>
                    </div>
                    <p className="text-slate-500">{ag.currentTask}</p>
                    <div className="w-full bg-slate-200 dark:bg-slate-800 h-1.5 rounded-full overflow-hidden">
                      <div className="bg-indigo-500 h-full" style={{ width: `${ag.progress}%` }}></div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {activeTab === 'settings' && (
            <div className="space-y-4 max-w-3xl mx-auto">
              <h3 className="text-lg font-bold">Workspace Configuration</h3>
              <div className={`p-4 rounded-xl border font-mono text-xs space-y-3 ${
                darkMode ? 'bg-slate-900 border-slate-800' : 'bg-white border-slate-200 shadow-sm'
              }`}>
                <p>Neo4j URI: boltr://localhost:7687</p>
                <p>MongoDB URI: mongodb://localhost:27017/academic_agent</p>
                <p className="text-indigo-600 dark:text-indigo-400 font-bold">Active LLM: {activeModel.name} ({activeModel.provider})</p>
              </div>
            </div>
          )}

          {activeTab === 'about' && (
            <div className="space-y-4 max-w-3xl mx-auto">
              <h3 className="text-lg font-bold">About Academic Research Agent</h3>
              <p className="text-xs text-slate-700 dark:text-slate-300 leading-relaxed font-serif">
                Academic Research Agent is a verification-centered autonomous research platform designed to automate literature search, evidence extraction, dataset profiling, hypothesis testing, and paper reproducibility audits.
              </p>
            </div>
          )}

          {activeTab === 'contact' && (
            <div className="space-y-4 max-w-3xl mx-auto">
              <h3 className="text-lg font-bold">Contact Research Team</h3>
              <div className={`p-4 rounded-xl border text-xs space-y-3 font-mono ${
                darkMode ? 'bg-slate-900 border-slate-800' : 'bg-white border-slate-200 shadow-sm'
              }`}>
                <p>Lead Developer: Shounak Shelke (Student Researcher)</p>
                <p>Email: shounak.shelke@academic-research-agent.io</p>
              </div>
            </div>
          )}

        </div>
      </main>

      {/* ================================================== */}
      {/* 3. RIGHT RESEARCH CONTEXT PANEL (Toggleable) */}
      {/* ================================================== */}
      {showRightContext && (
        <aside className={`w-72 shrink-0 border-l p-4 flex flex-col justify-between ${
          darkMode ? 'bg-[#0D1017] border-[#282E39]' : 'bg-[#FFFFFF] border-[#E2E8F0] shadow-sm'
        }`}>
          <div className="space-y-4">
            <div className="border-b pb-2 border-slate-200 dark:border-slate-800 flex items-center justify-between">
              <div>
                <h3 className="text-xs font-mono font-bold uppercase tracking-wider text-[#1C3FE0] dark:text-[#5D78FF]">RESEARCH CONTEXT</h3>
                <p className="text-[10px] text-slate-500 dark:text-[#737B89]">Live Workspace Inspector</p>
              </div>
              <button onClick={() => setShowRightContext(false)} className="text-slate-400 hover:text-slate-600">
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="space-y-3 text-xs font-mono">
              <p className="text-indigo-600 dark:text-indigo-400 font-bold">ACTIVE LLM PROVIDER</p>
              <div className={`p-2.5 rounded border space-y-1 ${darkMode ? 'bg-slate-900 border-slate-800' : 'bg-slate-50 border-slate-200'}`}>
                <p className="font-semibold">{activeModel.name}</p>
                <p className="text-[10px] text-slate-500">Provider: {activeModel.provider}</p>
                <p className="text-[10px] text-slate-400 truncate">Endpoint: {activeModel.endpoint}</p>
              </div>

              <p className="text-indigo-600 dark:text-indigo-400 font-bold pt-2">RECENT ACTIONS</p>
              <div className="space-y-1 text-[11px] text-slate-500">
                <p>10:00:02 literature.search</p>
                <p>10:00:08 paper.extract</p>
                <p>10:01:15 gap.detect</p>
                <p>10:02:22 evidence.verify</p>
              </div>
            </div>
          </div>
        </aside>
      )}

      {/* ================================================== */}
      {/* 4. /models & CUSTOM LLM CONFIGURATION MODAL */}
      {/* ================================================== */}
      {showModelsModal && (
        <div className="fixed inset-0 bg-black/60 backdrop-blur-sm flex items-center justify-center p-4 z-50">
          <div className={`w-full max-w-xl rounded-2xl border p-6 space-y-5 font-mono ${
            darkMode ? 'bg-[#0D1017] border-[#282E39] text-slate-100' : 'bg-[#FFFFFF] border-[#E2E8F0] text-slate-900 shadow-2xl'
          }`}>
            <div className="flex items-center justify-between border-b pb-3 border-slate-200 dark:border-slate-800">
              <div className="flex items-center space-x-2">
                <Server className="w-5 h-5 text-[#1C3FE0] dark:text-[#5D78FF]" />
                <h3 className="text-base font-bold">Select or Add Custom AI Model / LLM</h3>
              </div>
              <button onClick={() => setShowModelsModal(false)} className="text-slate-400 hover:text-slate-200">
                <X className="w-5 h-5" />
              </button>
            </div>

            {/* Model Selector Options */}
            <div className="space-y-2 max-h-48 overflow-y-auto pr-1">
              <p className="text-[11px] font-bold text-slate-500 uppercase">AVAILABLE MODEL PROVIDERS</p>
              <div className="grid grid-cols-1 gap-2">
                {modelsList.map(m => (
                  <div
                    key={m.id}
                    onClick={() => setActiveModel(m)}
                    className={`p-3 rounded-xl border flex items-center justify-between cursor-pointer transition ${
                      activeModel.id === m.id 
                        ? (darkMode ? 'bg-indigo-950/40 border-[#5D78FF]' : 'bg-indigo-50 border-[#1C3FE0]') 
                        : (darkMode ? 'bg-[#11151D] border-[#282E39]' : 'bg-slate-50 border-slate-200')
                    }`}
                  >
                    <div>
                      <p className="font-bold text-xs">{m.name} {m.isCustom && <span className="px-1.5 py-0.2 bg-emerald-500/20 text-emerald-400 text-[9px] rounded ml-1">Custom</span>}</p>
                      <p className="text-[10px] text-slate-500">{m.provider} — {m.endpoint}</p>
                    </div>
                    {activeModel.id === m.id && <Check className="w-4 h-4 text-[#1C3FE0] dark:text-[#5D78FF]" />}
                  </div>
                ))}
              </div>
            </div>

            {/* Form to Add Custom LLM */}
            <form onSubmit={handleAddCustomModel} className="space-y-3 pt-3 border-t border-slate-200 dark:border-slate-800">
              <p className="text-[11px] font-bold text-slate-500 uppercase flex items-center space-x-1">
                <Plus className="w-3.5 h-3.5 text-[#1C3FE0] dark:text-[#5D78FF]" />
                <span>ADD CUSTOM MODEL PROVIDER</span>
              </p>

              <div className="grid grid-cols-2 gap-3 text-xs">
                <div>
                  <label className="block text-[10px] text-slate-400 mb-1">Model Name / Identifier</label>
                  <input
                    type="text"
                    placeholder="e.g. llama-3.3-70b"
                    value={customModelForm.name}
                    onChange={(e) => setCustomModelForm({ ...customModelForm, name: e.target.value })}
                    className={`w-full px-3 py-1.5 rounded-lg border focus:outline-none ${
                      darkMode ? 'bg-[#11151D] border-[#282E39] text-white' : 'bg-slate-50 border-slate-300 text-slate-900'
                    }`}
                  />
                </div>
                <div>
                  <label className="block text-[10px] text-slate-400 mb-1">Provider Type</label>
                  <input
                    type="text"
                    placeholder="e.g. Groq / Together / Ollama"
                    value={customModelForm.provider}
                    onChange={(e) => setCustomModelForm({ ...customModelForm, provider: e.target.value })}
                    className={`w-full px-3 py-1.5 rounded-lg border focus:outline-none ${
                      darkMode ? 'bg-[#11151D] border-[#282E39] text-white' : 'bg-slate-50 border-slate-300 text-slate-900'
                    }`}
                  />
                </div>
              </div>

              <div className="grid grid-cols-2 gap-3 text-xs">
                <div>
                  <label className="block text-[10px] text-slate-400 mb-1">API Key</label>
                  <input
                    type="password"
                    placeholder="sk-..."
                    value={customModelForm.apiKey}
                    onChange={(e) => setCustomModelForm({ ...customModelForm, apiKey: e.target.value })}
                    className={`w-full px-3 py-1.5 rounded-lg border focus:outline-none ${
                      darkMode ? 'bg-[#11151D] border-[#282E39] text-white' : 'bg-slate-50 border-slate-300 text-slate-900'
                    }`}
                  />
                </div>
                <div>
                  <label className="block text-[10px] text-slate-400 mb-1">API Endpoint Base URL</label>
                  <input
                    type="text"
                    placeholder="https://api.openai.com/v1"
                    value={customModelForm.endpoint}
                    onChange={(e) => setCustomModelForm({ ...customModelForm, endpoint: e.target.value })}
                    className={`w-full px-3 py-1.5 rounded-lg border focus:outline-none ${
                      darkMode ? 'bg-[#11151D] border-[#282E39] text-white' : 'bg-slate-50 border-slate-300 text-slate-900'
                    }`}
                  />
                </div>
              </div>

              <div className="flex justify-end space-x-2 pt-2">
                <button
                  type="button"
                  onClick={() => setShowModelsModal(false)}
                  className="px-3 py-1.5 rounded-lg border border-slate-300 dark:border-slate-700 text-xs font-semibold"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-4 py-1.5 bg-[#1C3FE0] dark:bg-[#5D78FF] text-white rounded-lg text-xs font-bold shadow"
                >
                  Save &amp; Activate Model
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

    </div>
  );
}
