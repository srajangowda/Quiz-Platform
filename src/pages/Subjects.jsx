import React, { useEffect, useState } from 'react';
import { useParams, useNavigate, useLocation } from 'react-router-dom';
import api from '../services/api';
import { ArrowLeft, Book, ChevronRight } from 'lucide-react';

const Subjects = () => {
  const { examId } = useParams();
  const location = useLocation();
  const navigate = useNavigate();
  
  const [subjects, setSubjects] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const examName = location.state?.examName || "Exam";

  useEffect(() => {
    const fetchSubjects = async () => {
      try {
        const response = await api.get(`/subjects/${examId}`);
        setSubjects(response.data);
      } catch (err) {
        console.error(err);
        setError('Failed to fetch subjects.');
      } finally {
        setLoading(false);
      }
    };
    fetchSubjects();
  }, [examId]);

  const handleSubjectClick = (subjectId, subjectName) => {
    navigate(`/chapters/${subjectId}`, { state: { subjectName, examName } });
  };

  return (
    <div className="flex flex-col h-full">
      {/* Header */}
      <div className="bg-blue-600 text-white px-3 py-3 flex items-center gap-3">
        <button 
          onClick={() => navigate('/')}
          className="hover:bg-blue-700 p-1 rounded transition-colors"
        >
          <ArrowLeft size={20} />
        </button>
        <div className="w-8 h-8 rounded bg-blue-500 flex items-center justify-center">
          <Book size={16} />
        </div>
        <div>
          <h2 className="font-semibold">{examName}</h2>
          <span className="text-xs text-blue-200">Select a subject</span>
        </div>
      </div>

      {/* Subjects List */}
      <div className="flex-1 overflow-y-auto bg-white dark:bg-gray-800">
        {loading ? (
          <div className="p-4">
            {[1, 2, 3].map((n) => (
              <div key={n} className="flex items-center gap-3 p-3 animate-pulse">
                <div className="w-10 h-10 rounded bg-gray-200 dark:bg-gray-700" />
                <div className="flex-1">
                  <div className="h-4 bg-gray-200 dark:bg-gray-700 rounded w-1/3 mb-2" />
                  <div className="h-3 bg-gray-200 dark:bg-gray-700 rounded w-1/2" />
                </div>
              </div>
            ))}
          </div>
        ) : error ? (
          <div className="p-6 text-center text-red-500">
            <div className="text-4xl mb-2">⚠️</div>
            <p>{error}</p>
          </div>
        ) : (
          <div className="divide-y divide-gray-200 dark:divide-gray-700">
            {subjects.map((subject) => (
              <div 
                key={subject.id}
                onClick={() => handleSubjectClick(subject.id, subject.name)}
                className="flex items-center gap-3 p-4 hover:bg-gray-50 dark:hover:bg-gray-700 cursor-pointer transition-colors"
              >
                <div className="w-10 h-10 rounded-lg bg-green-100 dark:bg-green-900 flex items-center justify-center">
                  <Book className="text-green-600 dark:text-green-400" size={20} />
                </div>
                <div className="flex-1">
                  <h3 className="font-semibold text-gray-900 dark:text-gray-100">{subject.name}</h3>
                  <p className="text-sm text-gray-600 dark:text-gray-400">{subject.description}</p>
                </div>
                <ChevronRight className="text-gray-400" size={20} />
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default Subjects;