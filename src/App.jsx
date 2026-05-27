import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { QuizProvider } from './context/QuizContext';
import MainLayout from './layouts/MainLayout';
import Home from './pages/Home';
import Subjects from './pages/Subjects';
import Chapters from './pages/Chapters';
import Quiz from './pages/Quiz';
import Result from './pages/Result';
import Analytics from './pages/Analytics';

function App() {
  return (
    <QuizProvider>
      <Router>
        <Routes>
          <Route path="/" element={<MainLayout />}>
            <Route index element={<Home />} />
            <Route path="subjects/:examId" element={<Subjects />} />
            <Route path="chapters/:subjectId" element={<Chapters />} />
            <Route path="quiz/:sessionId" element={<Quiz />} />
            <Route path="result/:sessionId" element={<Result />} />
            <Route path="analytics" element={<Analytics />} />
            <Route path="*" element={<Home />} />
          </Route>
        </Routes>
      </Router>
    </QuizProvider>
  );
}

export default App;
