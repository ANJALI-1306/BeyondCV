import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import Ranking from './pages/Ranking'
import CandidateDetails from './pages/CandidateDetails'
import JobUpload from './pages/JobUpload'
import ResumeUpload from './pages/ResumeUpload'
import Explainability from './pages/Explainability'
import Analytics from './pages/Analytics'
import Copilot from './pages/Copilot'
import Settings from './pages/Settings'
import Login from './pages/Login'
import NotFound from './pages/NotFound'
import Layout from './components/Layout'
import ProtectedRoute from './components/ProtectedRoute'

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route
          path="/*"
          element={
            <ProtectedRoute>
              <Layout>
                <Routes>
                  <Route path="/" element={<Navigate to="/dashboard" replace />} />
                  <Route path="/dashboard" element={<Dashboard />} />
                  <Route path="/ranking" element={<Ranking />} />
                  <Route path="/candidate/:id" element={<CandidateDetails />} />
                  <Route path="/job-upload" element={<JobUpload />} />
                  <Route path="/resume-upload" element={<ResumeUpload />} />
                  <Route path="/explainability" element={<Explainability />} />
                  <Route path="/analytics" element={<Analytics />} />
                  <Route path="/copilot" element={<Copilot />} />
                  <Route path="/settings" element={<Settings />} />
                  <Route path="*" element={<NotFound />} />
                </Routes>
              </Layout>
            </ProtectedRoute>
          }
        />
      </Routes>
    </Router>
  )
}

export default App
