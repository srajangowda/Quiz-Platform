import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useQuiz } from '../context/QuizContext';
import api from '../services/api';
import { 
  Trophy, CheckCircle, XCircle, Clock, 
  RotateCcw, Home, Eye, ArrowRight 
} from 'lucide-react';

const Result = () => {
  const { sessionId } = useParams();
  const navigate = useNavigate();
  const { sessionScore, activeSession } = useQuiz();
  
  const [reviewData, setReviewData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showReview, setShowReview] = useState(false);

  useEffect(() => {
    if (!sessionScore) {
      navigate('/');
      return;
    }
    fetchReviewData();
  }, [sessionId]);

  const fetchReviewData = async () => {
    try {
      const response = await api.get(`/quiz/${sessionId}/review`);
      const { questions, responses } = response.data;
      
      // Combine questions with user responses
      const reviewItems = questions.map(question => {
        const userResponse = responses.find(r => r.question_id === question.id);
        return {
          question: question.question,
          options: question.options,
          correct_answer: question.correct_answer,
          user_answer: userResponse ? userResponse.selected_option : null,
          is_correct: userResponse ? userResponse.is_correct : false,
          response_time: userResponse ? userResponse.response_duration_sec : 0
        };
      });
      
      setReviewData(reviewItems);
    } catch (err) {
      console.error(err);
      setError('Failed to load review data');
    } finally {
      setLoading(false);
    }
  };

  const getScoreColor = (percentage) => {
    if (percentage >= 80) return 'text-green-600';
    if (percentage >= 60) return 'text-yellow-600';
    return 'text-red-600';
  };

  const getScoreMessage = (percentage) => {
    if (percentage >= 80) return 'Excellent! 🎉';
    if (percentage >= 60) return 'Good job! 👍';
    return 'Keep practicing! 💪';
  };

  if (!sessionScore) {
    return (
      <div className="h-screen flex items-center justify-center bg-gray-50 dark:bg-gray-900">
        <div className="text-center">
          <div className="w-8 h-8 border-4 border-blue-600 border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
          <p className="text-gray-600 dark:text-gray-400">Loading results...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="h-screen bg-gray-50 dark:bg-gray-900 flex flex-col">
      {/* Header */}
      <div className="bg-white dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700 p-4">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-lg bg-green-100 dark:bg-green-900 flex items-center justify-center">
            <Trophy className="text-green-600 dark:text-green-400" size={20} />
          </div>
          <div>
            <h1 className="text-lg font-semibold text-gray-900 dark:text-gray-100">Quiz Results</h1>
            <p className="text-sm text-gray-600 dark:text-gray-400">
              {activeSession?.chapterName || 'Quiz Complete'}
            </p>
          </div>
        </div>
      </div>

      {/* Results Content */}
      <div className="flex-1 overflow-y-auto p-6">
        <div className="max-w-2xl mx-auto space-y-6">
          
          {/* Score Card */}
          <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm border border-gray-200 dark:border-gray-700 p-6 text-center">
            <div className="mb-4">
              <div className={`text-6xl font-bold ${getScoreColor(sessionScore.score_percentage)}`}>
                {sessionScore.score_percentage}%
              </div>
              <p className="text-xl font-medium text-gray-900 dark:text-gray-100 mt-2">
                {getScoreMessage(sessionScore.score_percentage)}
              </p>
            </div>
            
            <div className="grid grid-cols-3 gap-4 mt-6">
              <div className="text-center">
                <div className="flex items-center justify-center w-12 h-12 bg-green-100 dark:bg-green-900 rounded-lg mx-auto mb-2">
                  <CheckCircle className="text-green-600 dark:text-green-400" size={20} />
                </div>
                <p className="text-2xl font-bold text-gray-900 dark:text-gray-100">{sessionScore.correct_answers}</p>
                <p className="text-sm text-gray-600 dark:text-gray-400">Correct</p>
              </div>
              
              <div className="text-center">
                <div className="flex items-center justify-center w-12 h-12 bg-red-100 dark:bg-red-900 rounded-lg mx-auto mb-2">
                  <XCircle className="text-red-600 dark:text-red-400" size={20} />
                </div>
                <p className="text-2xl font-bold text-gray-900 dark:text-gray-100">{sessionScore.answered_questions - sessionScore.correct_answers}</p>
                <p className="text-sm text-gray-600 dark:text-gray-400">Wrong</p>
              </div>
              
              <div className="text-center">
                <div className="flex items-center justify-center w-12 h-12 bg-blue-100 dark:bg-blue-900 rounded-lg mx-auto mb-2">
                  <Clock className="text-blue-600 dark:text-blue-400" size={20} />
                </div>
                <p className="text-2xl font-bold text-gray-900 dark:text-gray-100">{sessionScore.avg_response_time_sec}s</p>
                <p className="text-sm text-gray-600 dark:text-gray-400">Avg Time</p>
              </div>
            </div>
          </div>

          {/* Action Buttons */}
          <div className="flex flex-col sm:flex-row gap-3">
            <button
              onClick={() => setShowReview(!showReview)}
              className="flex-1 flex items-center justify-center gap-2 px-4 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors font-medium"
            >
              <Eye size={16} />
              {showReview ? 'Hide Review' : 'Review Answers'}
            </button>
            
            <button
              onClick={() => navigate('/')}
              className="flex-1 flex items-center justify-center gap-2 px-4 py-3 bg-gray-600 text-white rounded-lg hover:bg-gray-700 transition-colors font-medium"
            >
              <Home size={16} />
              Back to Home
            </button>
          </div>

          {/* Review Section */}
          {showReview && (
            <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm border border-gray-200 dark:border-gray-700 p-6">
              <h3 className="text-lg font-semibold text-gray-900 dark:text-gray-100 mb-4">Answer Review</h3>
              
              {loading ? (
                <div className="text-center py-8">
                  <div className="w-6 h-6 border-4 border-blue-600 border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
                  <p className="text-gray-600 dark:text-gray-400">Loading review...</p>
                </div>
              ) : error ? (
                <div className="text-center py-8 text-red-500">
                  <p>{error}</p>
                </div>
              ) : (
                <div className="space-y-4">
                  {reviewData.map((item, idx) => (
                    <div key={idx} className="border border-gray-200 dark:border-gray-700 rounded-lg p-4">
                      <div className="flex items-start gap-3 mb-3">
                        <span className="flex-shrink-0 w-6 h-6 bg-blue-100 dark:bg-blue-900 text-blue-600 dark:text-blue-400 rounded-full flex items-center justify-center text-sm font-medium">
                          {idx + 1}
                        </span>
                        <p className="text-gray-900 dark:text-gray-100 font-medium flex-1">
                          {item.question}
                        </p>
                      </div>
                      
                      <div className="ml-9 space-y-2">
                        <div className="flex items-center gap-2">
                          <span className="text-sm text-gray-600 dark:text-gray-400">Your answer:</span>
                          <span className={`text-sm font-medium ${
                            item.is_correct ? 'text-green-600' : 'text-red-600'
                          }`}>
                            {item.user_answer !== null ? item.options[item.user_answer] : 'No answer'}
                          </span>
                          {item.is_correct ? (
                            <CheckCircle size={16} className="text-green-600" />
                          ) : (
                            <XCircle size={16} className="text-red-600" />
                          )}
                        </div>
                        
                        {!item.is_correct && (
                          <div className="flex items-center gap-2">
                            <span className="text-sm text-gray-600 dark:text-gray-400">Correct answer:</span>
                            <span className="text-sm font-medium text-green-600">
                              {item.options[item.correct_answer]}
                            </span>
                          </div>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Result;