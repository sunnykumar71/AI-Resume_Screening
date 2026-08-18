import React, { useState } from 'react';
import { useLocation, Navigate, Link } from 'react-router-dom';
import { CheckCircle, XCircle, ArrowLeft, Info, HelpCircle, MessageSquare } from 'lucide-react';
import ChatBox from '../components/ChatBox';

export default function Dashboard() {
  const location = useLocation();
  const analysis = location.state?.analysis;
  const [activeQuestion, setActiveQuestion] = useState(null);

  if (!analysis) {
    return <Navigate to="/analyze" replace />;
  }

  const { match_percentage, matched_skills, missing_skills, resume_summary, recommendations, interview_questions } = analysis;

  // Determine progress color
  let progressColor = 'text-green-500';
  let bgProgressColor = 'bg-green-500';
  if (match_percentage < 50) {
    progressColor = 'text-red-500';
    bgProgressColor = 'bg-red-500';
  } else if (match_percentage < 75) {
    progressColor = 'text-yellow-500';
    bgProgressColor = 'bg-yellow-500';
  }

  return (
    <div className="max-w-5xl mx-auto mt-6 space-y-6">
      <div className="flex items-center justify-between mb-4">
        <Link to="/analyze" className="inline-flex items-center text-sm font-medium text-blue-600 hover:text-blue-500">
          <ArrowLeft className="mr-1 h-4 w-4" />
          Back to Analyze
        </Link>
        <h2 className="text-2xl font-bold text-gray-900">Analysis Dashboard</h2>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Match Score Card */}
        <div className="bg-white rounded-lg shadow p-6 flex flex-col items-center justify-center text-center">
          <h3 className="text-lg font-medium text-gray-700 mb-2">Overall Match</h3>
          <div className="relative flex items-center justify-center">
            {/* Simple CSS radial progress representation */}
            <div className={`text-5xl font-extrabold ${progressColor}`}>
              {match_percentage}%
            </div>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-2.5 mt-4">
            <div className={`h-2.5 rounded-full ${bgProgressColor}`} style={{ width: `${match_percentage}%` }}></div>
          </div>
        </div>

        {/* Summary Card */}
        <div className="bg-white rounded-lg shadow p-6 md:col-span-2 flex flex-col justify-center">
          <h3 className="text-lg font-medium text-gray-900 mb-3 flex items-center">
            <Info className="h-5 w-5 text-blue-500 mr-2" /> Resume Summary
          </h3>
          <p className="text-gray-600 leading-relaxed">{resume_summary}</p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Skills Analysis */}
        <div className="bg-white rounded-lg shadow p-6 space-y-6">
          <div>
            <h3 className="text-lg font-medium text-gray-900 mb-3 flex items-center">
              <CheckCircle className="h-5 w-5 text-green-500 mr-2" /> Matched Skills
            </h3>
            {matched_skills.length > 0 ? (
              <div className="flex flex-wrap gap-2">
                {matched_skills.map((skill, idx) => (
                  <span key={idx} className="px-3 py-1 bg-green-100 text-green-800 text-sm font-medium rounded-full">
                    {skill}
                  </span>
                ))}
              </div>
            ) : (
              <p className="text-sm text-gray-500">No matching skills found.</p>
            )}
          </div>

          <div>
            <h3 className="text-lg font-medium text-gray-900 mb-3 flex items-center">
              <XCircle className="h-5 w-5 text-red-500 mr-2" /> Missing Skills
            </h3>
            {missing_skills.length > 0 ? (
              <div className="flex flex-wrap gap-2">
                {missing_skills.map((skill, idx) => (
                  <span key={idx} className="px-3 py-1 bg-red-100 text-red-800 text-sm font-medium rounded-full">
                    {skill}
                  </span>
                ))}
              </div>
            ) : (
              <p className="text-sm text-gray-500">No missing skills! You're a great match.</p>
            )}
          </div>
        </div>

        {/* Recommendations & Interview Qs */}
        <div className="bg-white rounded-lg shadow p-6 space-y-6">
          <div>
             <h3 className="text-lg font-medium text-gray-900 mb-3">Actionable Recommendations</h3>
             <ul className="list-disc pl-5 space-y-2 text-sm text-gray-600">
               {recommendations.map((rec, idx) => (
                 <li key={idx}>{rec}</li>
               ))}
             </ul>
          </div>
          
          <div>
            <h3 className="text-lg font-medium text-gray-900 mb-3 flex items-center">
              <HelpCircle className="h-5 w-5 text-purple-500 mr-2" /> Interview Questions
            </h3>
            <ul className="space-y-3 max-h-96 overflow-y-auto pr-2 custom-scrollbar">
              {interview_questions.map((q, idx) => (
                <li key={idx} className="bg-purple-50 p-4 rounded-md text-sm text-purple-900 border border-purple-100 flex justify-between items-start gap-4 hover:shadow-sm transition-shadow">
                  <span className="mt-1 flex-1">{idx + 1}. {q}</span>
                  <button 
                    onClick={() => setActiveQuestion(q)}
                    className="flex-shrink-0 flex items-center gap-1 bg-purple-600 text-white px-3 py-1.5 rounded-md hover:bg-purple-700 transition-colors text-xs font-medium"
                  >
                    <MessageSquare className="h-3 w-3" /> Practice
                  </button>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </div>
      
      {activeQuestion && (
        <ChatBox 
          question={activeQuestion} 
          analysisId={analysis.id} 
          onClose={() => setActiveQuestion(null)} 
        />
      )}
    </div>
  );
}
