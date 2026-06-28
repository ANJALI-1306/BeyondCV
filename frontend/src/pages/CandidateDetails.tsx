import { useParams } from 'react-router-dom'
import { motion } from 'framer-motion'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Award, Briefcase, GraduationCap, Brain, ArrowLeft, Building2, Calendar } from 'lucide-react'
import { Link } from 'react-router-dom'
import { useCandidate } from '@/hooks'

export default function CandidateDetails() {
  const { id } = useParams<{ id: string }>()
  const { data: candidate, isLoading, error } = useCandidate(id || "")

  if (isLoading) {
    return (
      <div className="space-y-8">
        <div className="flex items-center gap-4">
          <Link to="/ranking">
            <Button variant="ghost" size="icon" className="text-white hover:bg-white/10">
              <ArrowLeft className="h-5 w-5" />
            </Button>
          </Link>
          <div>
            <h1 className="text-4xl font-bold gradient-text mb-2">Candidate Profile</h1>
            <p className="text-muted-foreground">Loading candidate information...</p>
          </div>
        </div>
      </div>
    )
  }

  if (error || !candidate) {
    return (
      <div className="space-y-8">
        <div className="flex items-center gap-4">
          <Link to="/ranking">
            <Button variant="ghost" size="icon" className="text-white hover:bg-white/10">
              <ArrowLeft className="h-5 w-5" />
            </Button>
          </Link>
          <div>
            <h1 className="text-4xl font-bold gradient-text mb-2">Candidate Profile</h1>
            <p className="text-muted-foreground">Error loading candidate. Please try again.</p>
          </div>
        </div>
      </div>
    )
  }
  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="flex items-center gap-4">
        <Link to="/ranking">
          <Button variant="ghost" size="icon" className="text-white hover:bg-white/10">
            <ArrowLeft className="h-5 w-5" />
          </Button>
        </Link>
        <div>
          <h1 className="text-4xl font-bold gradient-text mb-2">Candidate Profile</h1>
          <p className="text-muted-foreground">Detailed candidate information and analysis</p>
        </div>
      </div>

      {/* Profile Header */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <Card className="gradient-border">
          <CardContent className="p-6">
            <div className="flex items-start gap-6">
              <div className="flex h-24 w-24 items-center justify-center rounded-full bg-gradient-to-br from-purple-500 to-blue-500 text-3xl font-bold text-white">
                {candidate.headline?.charAt(0) || "C"}
              </div>
              <div className="flex-1">
                <div className="flex items-center gap-3 mb-2">
                  <h2 className="text-2xl font-bold text-white">{candidate.headline || "Unknown Candidate"}</h2>
                  {candidate.prediction_score && (
                    <Badge variant="secondary" className="bg-green-500/20 text-green-400 border-green-500/30">
                      Score: {(candidate.prediction_score * 100).toFixed(1)}%
                    </Badge>
                  )}
                </div>
                <p className="text-lg text-muted-foreground mb-2">{candidate.current_title || 'No title'}</p>
                <div className="flex flex-wrap gap-4 text-sm text-muted-foreground">
                  <div className="flex items-center gap-2">
                    <Building2 className="h-4 w-4" />
                    {candidate.current_company || 'No company'}
                  </div>
                  <div className="flex items-center gap-2">
                    <Calendar className="h-4 w-4" />
                    {candidate.years_of_experience?.toFixed(1) || 0} years experience
                  </div>
                </div>
                {candidate.summary && (
                  <p className="text-sm text-muted-foreground mt-4">{candidate.summary}</p>
                )}
              </div>
              <div className="flex gap-2">
                <Button className="bg-gradient-to-r from-purple-500 to-blue-500 hover:from-purple-600 hover:to-blue-600">
                  Contact
                </Button>
                <Button variant="outline" className="border-white/20 hover:bg-white/10">
                  Save
                </Button>
              </div>
            </div>
          </CardContent>
        </Card>
      </motion.div>

      {/* Details Grid */}
      <div className="grid gap-6 lg:grid-cols-2">
        {/* Skills */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.1 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Award className="h-5 w-5 text-purple-400" />
                Skills
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-3">
                {candidate.skills.length > 0 ? (
                  candidate.skills.map((skill) => (
                    <div key={skill.name}>
                      <div className="flex items-center justify-between mb-1">
                        <span className="text-sm font-medium text-white">{skill.name}</span>
                        {skill.proficiency && (
                          <span className="text-xs text-muted-foreground">{skill.proficiency}</span>
                        )}
                      </div>
                    </div>
                  ))
                ) : (
                  <p className="text-sm text-muted-foreground">No skills listed</p>
                )}
              </div>
            </CardContent>
          </Card>
        </motion.div>

        {/* Experience */}
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.2 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Briefcase className="h-5 w-5 text-blue-400" />
                Experience
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                {candidate.career_history.length > 0 ? (
                  candidate.career_history.map((exp, i) => (
                    <div key={i} className="flex items-start gap-3">
                      <div className="flex h-10 w-10 items-center justify-center rounded-full bg-gradient-to-br from-purple-500 to-blue-500 text-white font-bold">
                        {i + 1}
                      </div>
                      <div>
                        <p className="font-medium text-white">{exp.title}</p>
                        <p className="text-sm text-muted-foreground">{exp.company}</p>
                        <p className="text-xs text-muted-foreground">
                          {exp.start_date && exp.end_date 
                            ? `${exp.start_date} - ${exp.end_date}`
                            : exp.start_date || exp.end_date || 'No dates'}
                        </p>
                      </div>
                    </div>
                  ))
                ) : (
                  <p className="text-sm text-muted-foreground">No career history listed</p>
                )}
              </div>
            </CardContent>
          </Card>
        </motion.div>

        {/* Education */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.3 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <GraduationCap className="h-5 w-5 text-green-400" />
                Education
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                {candidate.education.length > 0 ? (
                  candidate.education.map((edu, i) => (
                    <div key={i} className="flex items-start gap-3">
                      <div className="flex h-10 w-10 items-center justify-center rounded-full bg-gradient-to-br from-purple-500 to-blue-500 text-white font-bold">
                        {i + 1}
                      </div>
                      <div>
                        <p className="font-medium text-white">{edu.degree}</p>
                        <p className="text-sm text-muted-foreground">{edu.institution}</p>
                        <p className="text-xs text-muted-foreground">{edu.end_year || ''}</p>
                      </div>
                    </div>
                  ))
                ) : (
                  <p className="text-sm text-muted-foreground">No education listed</p>
                )}
              </div>
            </CardContent>
          </Card>
        </motion.div>

        {/* AI Analysis */}
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.4 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Brain className="h-5 w-5 text-pink-400" />
                AI Analysis
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                <div>
                  <p className="text-sm font-medium text-white mb-2">Strengths</p>
                  <div className="flex flex-wrap gap-2">
                    {['Strong technical skills', 'Leadership experience', 'Consistent career growth'].map((strength) => (
                      <Badge key={strength} variant="secondary" className="bg-green-500/20 text-green-400 border-green-500/30">
                        {strength}
                      </Badge>
                    ))}
                  </div>
                </div>
                <div>
                  <p className="text-sm font-medium text-white mb-2">Areas for Improvement</p>
                  <div className="flex flex-wrap gap-2">
                    {['Cloud certifications', 'Team management'].map((area) => (
                      <Badge key={area} variant="outline" className="border-white/20">
                        {area}
                      </Badge>
                    ))}
                  </div>
                </div>
              </div>
            </CardContent>
          </Card>
        </motion.div>
      </div>
    </div>
  )
}
