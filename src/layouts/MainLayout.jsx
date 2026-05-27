import React from 'react';
import { Outlet, useNavigate, useLocation } from 'react-router-dom';
import { useQuiz } from '../context/QuizContext';
import { Sun, Moon, BookOpen, BarChart3 } from 'lucide-react';

const MainLayout = () => {
  const navigate = useNavigate();
  const location = useLocation();
  const { theme, toggleTheme } = useQuiz();

  const isQuizRoute = location.pathname.startsWith('/quiz') || location.pathname.startsWith('/result');
  const isAnalyticsRoute = location.pathname === '/analytics';
  const isSidebarRoute = location.pathname === '/' || location.pathname.startsWith('/subject') || location.pathname.startsWith('/chapter');

  return (
    <div className="h-screen bg-gray-100 dark:bg-gray-900 flex overflow-hidden">
      {/* Left Sidebar */}
      {!isQuizRoute && (
        <div className="w-80 bg-white dark:bg-gray-800 border-r border-gray-200 dark:border-gray-700 flex flex-col">
          {/* Header */}
          <div className="bg-blue-600 text-white p-4 flex items-center justify-between">
            <div className="flex items-center gap-2">
              <BookOpen size={24} />
              <h1 className="text-lg font-bold">Quiz Platform</h1>
            </div>
            <div className="flex items-center gap-2">
              <button 
                onClick={toggleTheme}
                className="hover:bg-blue-700 p-2 rounded transition-colors"
                title="Toggle Theme"
              >
                {theme === 'dark' ? <Sun size={20} /> : <Moon size={20} />}
              </button>
            </div>
          </div>

          {/* Navigation */}
          <div className="bg-blue-600 text-white px-4 pb-3">
            <div className="flex text-sm font-medium">
              <button 
                onClick={() => navigate('/')}
                className={`flex-1 pb-2 border-b-2 transition-all duration-150 flex items-center justify-center gap-2 ${
                  isSidebarRoute
                    ? 'border-white text-white' 
                    : 'border-transparent text-blue-200 hover:text-white'
                }`}
              >
                <BookOpen size={16} />
                <span>Exams</span>
              </button>
              <button 
                onClick={() => navigate('/analytics')}
                className={`flex-1 pb-2 border-b-2 transition-all duration-150 flex items-center justify-center gap-2 ${
                  isAnalyticsRoute 
                    ? 'border-white text-white' 
                    : 'border-transparent text-blue-200 hover:text-white'
                }`}
              >
                <BarChart3 size={16} />
                <span>Analytics</span>
              </button>
            </div>
          </div>

          {/* Sidebar Content */}
          <div className="flex-1 overflow-hidden">
            {isSidebarRoute && <Outlet />}
          </div>
        </div>
      )}

      {/* Main Content Area */}
      <div className={`flex-1 flex flex-col bg-gray-50 dark:bg-gray-900 ${isQuizRoute ? 'w-full' : ''}`}>
        {isAnalyticsRoute ? (
          <Outlet />
        ) : isQuizRoute ? (
          <Outlet />
        ) : (
          <div className="flex-1 flex items-center justify-center">
            <div className="text-center text-gray-500 dark:text-gray-400">
              <BookOpen size={64} className="mx-auto mb-4 text-gray-300 dark:text-gray-600" />
              <h3 className="text-xl font-medium mb-2">Welcome to Quiz Platform</h3>
              <p className="text-sm">Select an exam from the sidebar to start</p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default MainLayout;