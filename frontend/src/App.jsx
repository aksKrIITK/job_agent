import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Briefcase, MapPin, CheckCircle, XCircle, Search, Clock, Bot, Cpu } from 'lucide-react';

const API_BASE = 'http://localhost:8000/api';

function App() {
  const [jobs, setJobs] = useState([]);
  const [query, setQuery] = useState('Agentic AI');
  const [location, setLocation] = useState('Remote');
  const [isHunting, setIsHunting] = useState(false);
  const [profile, setProfile] = useState(null);

  useEffect(() => {
    fetchJobs();
    fetchProfile();
  }, []);

  const fetchJobs = async () => {
    try {
      const res = await axios.get(`${API_BASE}/jobs`);
      setJobs(res.data);
    } catch (error) {
      console.error("Failed to fetch jobs", error);
    }
  };

  const fetchProfile = async () => {
    try {
      const res = await axios.get(`${API_BASE}/profile`);
      setProfile(res.data);
    } catch (error) {
      console.error("Failed to fetch profile", error);
    }
  }

  const startHunt = async () => {
    setIsHunting(true);
    try {
      await axios.post(`${API_BASE}/hunt?query=${query}&location=${location}`);
      // Simulating a background process by polling for new jobs after a few seconds
      setTimeout(() => {
        fetchJobs();
        setIsHunting(false);
      }, 5000);
    } catch (error) {
      console.error("Hunt failed", error);
      setIsHunting(false);
    }
  };

  const approveJob = async (id) => {
    try {
      await axios.post(`${API_BASE}/jobs/${id}/approve`);
      fetchJobs();
    } catch (error) {
      console.error("Failed to approve job", error);
    }
  };

  const applyJob = async (id) => {
    try {
      await axios.post(`${API_BASE}/jobs/${id}/apply`);
      fetchJobs();
    } catch (error) {
      console.error("Failed to apply to job", error);
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 font-sans text-slate-800">
      {/* Header */}
      <header className="bg-white border-b border-slate-200 sticky top-0 z-10 shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-2">
            <Bot className="w-8 h-8 text-blue-600" />
            <h1 className="text-2xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-indigo-600">
              JobAgent AI
            </h1>
          </div>
          {profile && (
            <div className="flex items-center space-x-4 text-sm font-medium">
              <span className="text-slate-500">Logged in as</span>
              <span className="bg-slate-100 px-3 py-1 rounded-full text-slate-700">{profile.name}</span>
            </div>
          )}
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        
        {/* Control Panel */}
        <div className="bg-white rounded-2xl shadow-sm border border-slate-200 p-6 mb-8 flex flex-col md:flex-row items-center space-y-4 md:space-y-0 md:space-x-4">
          <div className="flex-1 w-full">
            <label className="block text-xs font-semibold text-slate-500 uppercase tracking-wider mb-1">Job Title / Query</label>
            <div className="relative">
              <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-slate-400" />
              <input 
                type="text" 
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                className="w-full pl-10 pr-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-shadow"
              />
            </div>
          </div>
          <div className="flex-1 w-full">
            <label className="block text-xs font-semibold text-slate-500 uppercase tracking-wider mb-1">Location</label>
            <div className="relative">
              <MapPin className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-slate-400" />
              <input 
                type="text" 
                value={location}
                onChange={(e) => setLocation(e.target.value)}
                className="w-full pl-10 pr-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-shadow"
              />
            </div>
          </div>
          <div className="w-full md:w-auto pt-5">
            <button 
              onClick={startHunt}
              disabled={isHunting}
              className={`w-full md:w-auto flex items-center justify-center space-x-2 px-6 py-2 rounded-lg font-medium text-white transition-all ${isHunting ? 'bg-indigo-400 cursor-not-allowed' : 'bg-indigo-600 hover:bg-indigo-700 hover:shadow-md'}`}
            >
              {isHunting ? (
                <>
                  <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                  <span>Hunting...</span>
                </>
              ) : (
                <>
                  <Cpu className="w-5 h-5" />
                  <span>Deploy Crawler</span>
                </>
              )}
            </button>
          </div>
        </div>

        {/* Job Dashboard */}
        <div>
          <h2 className="text-xl font-bold mb-4 flex items-center text-slate-800">
            <Briefcase className="w-5 h-5 mr-2 text-slate-500" />
            Curated Job Matches
          </h2>
          
          {jobs.length === 0 ? (
            <div className="text-center py-20 bg-white rounded-2xl border border-slate-200 border-dashed">
              <Bot className="w-16 h-16 mx-auto text-slate-300 mb-4" />
              <p className="text-slate-500 text-lg">No jobs found yet. Deploy the crawler to start hunting!</p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">
              {jobs.map((job) => (
                <div key={job.id} className="bg-white rounded-2xl p-6 shadow-sm border border-slate-200 hover:shadow-lg transition-all flex flex-col h-full relative group">
                  
                  {/* Status Badge */}
                  <div className="absolute top-4 right-4">
                    {job.status === 'NEW' && <span className="px-2 py-1 text-xs font-semibold bg-gray-100 text-gray-600 rounded-full">New</span>}
                    {job.status === 'MATCHED' && <span className="px-2 py-1 text-xs font-semibold bg-blue-100 text-blue-600 rounded-full flex items-center"><Clock className="w-3 h-3 mr-1"/> Matched</span>}
                    {job.status === 'REJECTED' && <span className="px-2 py-1 text-xs font-semibold bg-red-100 text-red-600 rounded-full">Low Match</span>}
                    {job.status === 'APPROVED' && <span className="px-2 py-1 text-xs font-semibold bg-amber-100 text-amber-600 rounded-full">Ready to Apply</span>}
                    {job.status === 'APPLIED' && <span className="px-2 py-1 text-xs font-semibold bg-green-100 text-green-600 rounded-full flex items-center"><CheckCircle className="w-3 h-3 mr-1"/> Applied</span>}
                  </div>

                  <h3 className="text-lg font-bold text-slate-900 pr-20">{job.title}</h3>
                  <div className="flex items-center text-sm text-slate-500 mt-1 mb-4 space-x-3">
                    <span className="font-medium text-slate-700">{job.company}</span>
                    <span>•</span>
                    <span className="flex items-center"><MapPin className="w-3 h-3 mr-1"/>{job.location}</span>
                  </div>
                  
                  <p className="text-sm text-slate-600 flex-grow mb-4 line-clamp-3">
                    {job.description}
                  </p>

                  <div className="bg-slate-50 rounded-xl p-4 mb-4 border border-slate-100">
                    <div className="flex justify-between items-end mb-2">
                      <span className="text-xs font-bold text-slate-500 uppercase tracking-wider">AI Match Score</span>
                      <span className={`text-2xl font-black ${job.match_score >= 80 ? 'text-green-500' : job.match_score >= 60 ? 'text-blue-500' : 'text-slate-400'}`}>
                        {job.match_score ? Math.round(job.match_score) : '--'}%
                      </span>
                    </div>
                    <p className="text-xs text-slate-500 italic line-clamp-2">
                      "{job.match_reasoning || 'Awaiting analysis...'}"
                    </p>
                  </div>

                  <div className="flex space-x-2 mt-auto">
                    {job.status === 'MATCHED' && (
                      <button 
                        onClick={() => approveJob(job.id)}
                        className="flex-1 bg-white border-2 border-indigo-600 text-indigo-600 hover:bg-indigo-50 font-semibold py-2 rounded-lg transition-colors flex items-center justify-center text-sm"
                      >
                        Approve for Auto-Apply
                      </button>
                    )}
                    {job.status === 'APPROVED' && (
                      <button 
                        onClick={() => applyJob(job.id)}
                        className="flex-1 bg-green-600 hover:bg-green-700 text-white font-semibold py-2 rounded-lg transition-colors flex items-center justify-center text-sm"
                      >
                        Trigger AI Applier
                      </button>
                    )}
                     <a 
                      href={job.url} 
                      target="_blank" 
                      rel="noreferrer"
                      className="px-4 py-2 bg-slate-100 hover:bg-slate-200 text-slate-600 font-medium rounded-lg transition-colors text-sm flex items-center justify-center"
                    >
                      View
                    </a>
                  </div>

                </div>
              ))}
            </div>
          )}
        </div>
      </main>
    </div>
  )
}

export default App
