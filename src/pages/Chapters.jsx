import React, { useEffect, useState } from 'react';
import { useParams, useNavigate, useLocation } from 'react-router-dom';
import api from '../services/api';
import { useQuiz } from '../context/QuizContext';
import { ArrowLeft, FileText, Play, Loader2 } from 'lucide-react';

const Chapters = () => {
  const { subjectId } = useParams();
  const location = useLocation();
  const navigate = useNavigate();
  const { guestId, setActiveSession, setCurrentQuestions } = useQuiz();

  const [chapters, setChapters] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [startingQuiz, setStartingQuiz] = useState(false);
  const [startingChapterId, setStartingChapterId] = useState(null);

  const subjectName = location.state?.subjectName || "Subject";
  const examName = location.state?.examName || "Exam";

  useEffect(() => {
    const fetchChapters = async () => {
      try {
        const response = await api.get(`/chapters/${subjectId}`);
        setChapters(response.data);
      } catch (err) {
        console.error(err);
        setError('Failed to load chapters.');
      } finally {
        setLoading(false);
      }
    };
    fetchChapters();
  }, [subjectId]);

  const handleChapterClick = async (chapterId, chapterName) => {
    if (startingQuiz) return;
    
    setStartingQuiz(true);
    setStartingChapterId(chapterId);

    try {
      const response = await api.post('/quiz/start', {
        chapter_id: chapterId,
        guest_id: guestId
      });

      const { session_id, total_questions } = response.data;
      const questionsResponse = await api.get(`/quiz/${session_id}/questions`);

      setActiveSession({
        sessionId: session_id,
        chapterId,
        chapterName,
        subjectName,
        examName,
        totalQuestions: total_questions,
        currentQuestionIndex: 0,
        startTime: new Date()
      });
      setCurrentQuestions(questionsResponse.data);

      navigate(`/quiz/${session_id}`);
    } catch (err) {
      console.error(err);
      alert('Could not start quiz. Please try again.');
      setStartingQuiz(false);
      setStartingChapterId(null);
    }
  };

  return (
    <div className="flex flex-col h-full">
      {/* Header */}
      <div className="bg-blue-600 text-white px-3 py-3 flex items-center gap-3">
        <button 
          onClick={() => navigate(-1)}
          className="hover:bg-blue-700 p-1 rounded transition-colors"
        >
          <ArrowLeft size={20} />
        </button>
        <div className="w-8 h-8 rounded bg-blue-500 flex items-center justify-center">
          <FileText size={16} />
        </div>
        <div>
          <h2 className="font-semibold">{subjectName}</h2>
          <span className="text-xs text-blue-200">Select a chapter</span>
        </div>
      </div>

      {/* Chapters List */}
      <div className="flex-1 overflow-y-auto p-4 bg-gray-50 dark:bg-gray-900">
        {loading ? (
          <div className="space-y-3">
            {[1, 2, 3].map((n) => (
              <div key={n} className="bg-white dark:bg-gray-800 rounded-lg p-4 animate-pulse">
                <div className="h-4 bg-gray-200 dark:bg-gray-700 rounded w-1/2 mb-2" />
                <div className="h-3 bg-gray-200 dark:bg-gray-700 rounded w-3/4" />
              </div>
            ))}
          </div>
        ) : error ? (
          <div className="text-center text-red-500 bg-white dark:bg-gray-800 rounded-lg p-6">
            <div className="text-4xl mb-2">⚠️</div>
            <p>{error}</p>
          </div>
        ) : (
          <div className="space-y-3">
            {chapters.map((chapter, idx) => {
              const isStartingThis = startingQuiz && startingChapterId === chapter.id;
              
              return (
                <div 
                  key={chapter.id}
                  onClick={() => handleChapterClick(chapter.id, chapter.name)}
                  className="bg-white dark:bg-gray-800 rounded-lg p-4 cursor-pointer hover:shadow-md transition-all border border-gray-200 dark:border-gray-700"
                >
                  <div className="flex justify-between items-center">
                    <div className="flex items-center gap-3 flex-1">
                      <div className="w-10 h-10 rounded-lg bg-purple-100 dark:bg-purple-900 flex items-center justify-center">
                        <FileText className="text-purple-600 dark:text-purple-400" size={20} />
                      </div>
                      <div className="flex-1">
                        <span className="text-xs font-medium text-blue-600 dark:text-blue-400 uppercase block mb-1">
                          Chapter {idx + 1}
                        </span>
                        <h3 className="font-semibold text-gray-900 dark:text-gray-100">
                          {chapter.name}
                        </h3>
                        <p className="text-sm text-gray-600 dark:text-gray-400 mt-1">
                          {chapter.description}
                        </p>
                      </div>
                    </div>
                    <div className="ml-4">
                      {isStartingThis ? (
                        <div className="w-10 h-10 rounded-full bg-blue-100 dark:bg-blue-900 flex items-center justify-center">
                          <Loader2 className="text-blue-600 animate-spin" size={20} />
                        </div>
                      ) : (
                        <div className="w-10 h-10 rounded-full bg-blue-600 hover:bg-blue-700 flex items-center justify-center text-white transition-colors">
                          <Play size={16} fill="white" />
                        </div>
                      )}
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
};

export default Chapters;