import React from 'react';
import { Link } from 'react-router-dom';
import { FileSearch, Target, Briefcase } from 'lucide-react';

export default function Home() {
  return (
    <div className="flex flex-col items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-3xl text-center">
        <h1 className="text-4xl font-extrabold text-gray-900 sm:text-5xl md:text-6xl">
          <span className="block">Find the Perfect Candidate</span>
          <span className="block text-blue-600">Faster with AI</span>
        </h1>
        <p className="mt-3 max-w-md mx-auto text-base text-gray-500 sm:text-lg md:mt-5 md:text-xl md:max-w-3xl">
          Automate your resume screening process. Upload resumes, compare them against job descriptions, and get instant similarity scores, extracted skills, and interview questions.
        </p>
        <div className="mt-5 max-w-md mx-auto sm:flex sm:justify-center md:mt-8">
          <div className="rounded-md shadow">
            <Link to="/analyze" className="w-full flex items-center justify-center px-8 py-3 border border-transparent text-base font-medium rounded-md text-white bg-blue-600 hover:bg-blue-700 md:py-4 md:text-lg md:px-10">
              Start Screening
            </Link>
          </div>
          <div className="mt-3 rounded-md shadow sm:mt-0 sm:ml-3">
            <Link to="/history" className="w-full flex items-center justify-center px-8 py-3 border border-transparent text-base font-medium rounded-md text-blue-600 bg-white hover:bg-gray-50 md:py-4 md:text-lg md:px-10">
              View History
            </Link>
          </div>
        </div>
      </div>

      <div className="mt-20 grid grid-cols-1 gap-8 sm:grid-cols-3">
        <div className="pt-6">
          <div className="flow-root bg-white rounded-lg px-6 pb-8 shadow-sm h-full">
            <div className="-mt-6">
              <div>
                <span className="inline-flex items-center justify-center p-3 bg-blue-500 rounded-md shadow-lg">
                  <FileSearch className="h-6 w-6 text-white" aria-hidden="true" />
                </span>
              </div>
              <h3 className="mt-8 text-lg font-medium text-gray-900 tracking-tight">AI Parsing</h3>
              <p className="mt-5 text-base text-gray-500">
                Instantly extract text and key skills from uploaded PDF resumes using advanced PyPDF parsing.
              </p>
            </div>
          </div>
        </div>

        <div className="pt-6">
          <div className="flow-root bg-white rounded-lg px-6 pb-8 shadow-sm h-full">
            <div className="-mt-6">
              <div>
                <span className="inline-flex items-center justify-center p-3 bg-blue-500 rounded-md shadow-lg">
                  <Target className="h-6 w-6 text-white" aria-hidden="true" />
                </span>
              </div>
              <h3 className="mt-8 text-lg font-medium text-gray-900 tracking-tight">Semantic Matching</h3>
              <p className="mt-5 text-base text-gray-500">
                Leverage Sentence Transformers to calculate semantic similarity between candidates and job descriptions.
              </p>
            </div>
          </div>
        </div>

        <div className="pt-6">
          <div className="flow-root bg-white rounded-lg px-6 pb-8 shadow-sm h-full">
            <div className="-mt-6">
              <div>
                <span className="inline-flex items-center justify-center p-3 bg-blue-500 rounded-md shadow-lg">
                  <Briefcase className="h-6 w-6 text-white" aria-hidden="true" />
                </span>
              </div>
              <h3 className="mt-8 text-lg font-medium text-gray-900 tracking-tight">Actionable Insights</h3>
              <p className="mt-5 text-base text-gray-500">
                Get recommended interview questions, identify missing skills, and read AI-generated candidate summaries.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
