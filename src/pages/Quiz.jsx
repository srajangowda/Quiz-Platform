import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useQuiz } from '../context/QuizContext';
import api from '../services/api';
import { Clock, CheckCircle, ArrowRight } from 'lucide-react';

const Quiz = () => {
  const { sessionId } = useParams();
  const navigate = useNavigate();
  const { activeSession, currentQuestions, setSessionScore } = useQuiz();

  const [currentIdx, setCurrentIdx] = useState(0);
  const [selectedOption, setSelectedOption] = useState(null);
  const [isAnswered, setIsAnswered] = useState(false);
  const [questionShownAt, setQuestionShownAt] = useState(null);
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    if (!activeSession || currentQuestions.length === 0) {
      navigate('/');
      return;
    }
    setQuestionShownAt(new Date());
  }, [currentIdx]);

  const handleOptionSelect = (optionIdx) => {
    if (isAnswered) return;
    setSelectedOption(optionIdx);
  };

  const handleNext = async () => {
    if (selectedOption === null) {
      alert('Please select an answer');
      return;
    }

    setSubmitting(true);
    const answeredTime = new Date();

    try {
      const activeQ = currentQuestions[currentIdx];
      await api.post('/quiz/answer', {
        session_id: sessionId,
        question_id: activeQ.id,
        selected_option: selectedOption,
        question_shown_at: questionShownAt.toISOString(),
        answered_at: answeredTime.toISOString()
      });

      setIsAnswered(true);
      
      setTimeout(() => {
        const nextIndex = currentIdx + 1;
        if (nextIndex < currentQuestions.length) {
          setCurrentIdx(nextIndex);
          setSelectedOption(null);
          setIsAnswered(false);
          setQuestionShownAt(new Date());
        } else {
          handleCompleteQuiz();
        }
        setSubmitting(false);
      }, 1000);

    } catch (err) {
      console.error(err);
      alert('Error submitting answer.');
      setSubmitting(false);
    }
  };

  const handleCompleteQuiz = async () => {
    try {
      const response = await api.post('/quiz/complete', {
        session_id: sessionId
      });

      setSessionScore(response.data);
      navigate(`/result/${sessionId}`);
    } catch (err) {
      console.error(err);
      alert('Error completing quiz.');
    }
  };

  if (!activeSession || currentQuestions.length === 0) {
    return (
      <div className="h-screen flex items-center justify-center bg-gray-50 dark:bg-gray-900">
        <div className="text-center">
          <div className="w-8 h-8 border-4 border-blue-600 border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
          <p className="text-gray-600 dark:text-gray-400">Loading quiz...</p>
        </div>
      </div>
    );
  }

  const currentQuestion = currentQuestions[currentIdx];
  const progress = ((currentIdx + 1) / currentQuestions.length) * 100;

  return (
    <div className="h-screen bg-gray-50 dark:bg-gray-900 flex flex-col">
      {/* Header */}
      <div className="bg-white dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700 p-4">
        <div className="flex items-center justify-between mb-3">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-lg bg-blue-100 dark:bg-blue-900 flex items-center justify-center">
              <CheckCircle className="text-blue-600 dark:text-blue-400" size={20} />
            </div>
            <div>
              <h1 className="text-lg font-semibold text-gray-900 dark:text-gray-100">
                {activeSession.chapterName}
              </h1>
              <p className="text-sm text-gray-600 dark:text-gray-400">
                {activeSession.subjectName}
              </p>
            </div>
          </div>
          <div className="flex items-center gap-2 text-sm text-gray-600 dark:text-gray-400">
            <Clock size={16} />
            <span>Question {currentIdx + 1} of {currentQuestions.length}</span>
          </div>
        </div>
        
        {/* Progress Bar */}
        <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2">
          <div 
            className="bg-blue-600 h-2 rounded-full transition-all duration-300"
            style={{ width: `${progress}%` }}
          />
        </div>
      </div>

      {/* Question */}
      <div className="flex-1 flex items-center justify-center p-6">
        <div className="max-w-2xl w-full">
          <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm border border-gray-200 dark:border-gray-700 p-6">
            <div className="mb-6">
              <span className="inline-block px-3 py-1 bg-blue-100 dark:bg-blue-900 text-blue-800 dark:text-blue-200 text-xs font-medium rounded-full mb-4">
                Question {currentIdx + 1}
              </span>
              <h2 className="text-xl font-medium text-gray-900 dark:text-gray-100">
                {currentQuestion.question}
              </h2>
            </div>

            <div className="space-y-3 mb-6">
              {currentQuestion.options.map((option, idx) => (
                <button
                  key={idx}
                  onClick={() => handleOptionSelect(idx)}
                  disabled={isAnswered}
                  className={`w-full text-left p-4 rounded-lg border transition-all ${
                    selectedOption === idx
                      ? 'border-blue-500 bg-blue-50 dark:bg-blue-900/20 shadow-sm'
                      : 'border-gray-200 dark:border-gray-700 hover:bg-gray-50 dark:hover:bg-gray-700'
                  } ${isAnswered ? 'cursor-not-allowed opacity-60' : 'cursor-pointer hover:shadow-sm'}`}
                >
                  <div className="flex items-center gap-3">
                    <div className={`w-5 h-5 rounded-full border-2 flex items-center justify-center ${
                      selectedOption === idx
                        ? 'border-blue-500 bg-blue-500'
                        : 'border-gray-300 dark:border-gray-600'
                    }`}>
                      {selectedOption === idx && (
                        <div className="w-2 h-2 bg-white rounded-full"></div>
                      )}
                    </div>
                    <span className="text-gray-900 dark:text-gray-100 font-medium">
                      {String.fromCharCode(65 + idx)}.
                    </span>
                    <span className="text-gray-900 dark:text-gray-100">{option}</span>
                  </div>
                </button>
              ))}
            </div>

            <div className="flex justify-end">
              <button
                onClick={handleNext}
                disabled={selectedOption === null || submitting}
                className="flex items-center gap-2 px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors font-medium"
              >
                {submitting ? (
                  <>
                    <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                    <span>Submitting...</span>
                  </>
                ) : (
                  <>
                    <span>
                      {currentIdx + 1 === currentQuestions.length ? 'Finish Quiz' : 'Next Question'}
                    </span>
                    <ArrowRight size={16} />
                  </>
                )}
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Quiz;