import { useState } from 'react'
import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Textarea } from '@/components/ui/textarea'
import { Input } from '@/components/ui/input'
import { Badge } from '@/components/ui/badge'
import { Search, Filter, Download, ArrowUpDown, Loader2 } from 'lucide-react'
import { useBatchRank, useCandidates } from '@/hooks'
import { RankingResult, CandidateResponse } from '@/types'
import { Link } from 'react-router-dom'

export default function Ranking() {
  const [jobDescription, setJobDescription] = useState('')
  const [rankedCandidates, setRankedCandidates] = useState<RankingResult[]>([])
  
  const { data: candidates } = useCandidates()
  const batchRank = useBatchRank()

  const handleRank = async () => {
    if (!jobDescription.trim()) return
    
    try {
      const result = await batchRank.mutateAsync(jobDescription)
      setRankedCandidates(result.ranked_candidates || [])
    } catch (error) {
      console.error('Ranking failed:', error)
    }
  }

  const getCandidateById = (candidateId: string): CandidateResponse | undefined => {
    return candidates?.find(c => c.candidate_id === candidateId)
  }

  return (
    <div className="space-y-8">
      {/* Header */}
      <div>
        <h1 className="text-4xl font-bold gradient-text mb-2">Candidate Ranking</h1>
        <p className="text-muted-foreground">Upload job description and rank candidates</p>
      </div>

      {/* Job Description Upload */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <Card className="gradient-border">
          <CardHeader>
            <CardTitle>Job Description</CardTitle>
            <CardDescription>
              Paste the job description to rank candidates
            </CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <Textarea
              placeholder="Paste job description here..."
              value={jobDescription}
              onChange={(e) => setJobDescription(e.target.value)}
              className="min-h-[200px] bg-white/5 border-white/10 text-white placeholder:text-muted-foreground"
            />
            <div className="flex gap-4">
              <Button 
                className="bg-gradient-to-r from-purple-500 to-blue-500 hover:from-purple-600 hover:to-blue-600"
                onClick={handleRank}
                disabled={batchRank.isPending || !jobDescription.trim()}
              >
                {batchRank.isPending ? (
                  <>
                    <Loader2 className="h-4 w-4 mr-2 animate-spin" />
                    Ranking...
                  </>
                ) : (
                  <>
                    <ArrowUpDown className="h-4 w-4 mr-2" />
                    Analyze & Rank
                  </>
                )}
              </Button>
              <span className="text-sm text-muted-foreground self-center">
                {candidates?.length || 0} candidates available
              </span>
            </div>
          </CardContent>
        </Card>
      </motion.div>

      {/* Filters and Search */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.1 }}
        className="flex gap-4"
      >
        <div className="flex-1 relative">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
          <Input
            placeholder="Search candidates..."
            className="pl-10 bg-white/5 border-white/10 text-white placeholder:text-muted-foreground"
          />
        </div>
        <Button variant="outline" className="border-white/20 hover:bg-white/10">
          <Filter className="h-4 w-4 mr-2" />
          Filters
        </Button>
        <Button variant="outline" className="border-white/20 hover:bg-white/10">
          <Download className="h-4 w-4 mr-2" />
          Export CSV
        </Button>
      </motion.div>

      {/* Candidates Table */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.2 }}
      >
        <Card className="gradient-border">
          <CardHeader>
            <CardTitle>Ranked Candidates</CardTitle>
            <CardDescription>
              Candidates ranked by match score
            </CardDescription>
          </CardHeader>
          <CardContent>
            {rankedCandidates.length === 0 ? (
              <div className="text-center py-12 text-muted-foreground">
                <p>No candidates ranked yet. Enter a job description and click "Analyze & Rank".</p>
              </div>
            ) : (
              <div className="space-y-4">
                {rankedCandidates.map((result) => {
                  const candidate = getCandidateById(result.candidate_id)
                  return (
                    <div
                      key={result.candidate_id}
                      className="flex items-center gap-4 p-4 rounded-lg bg-white/5 hover:bg-white/10 transition-colors cursor-pointer"
                    >
                      <div className="flex h-12 w-12 items-center justify-center rounded-full bg-gradient-to-br from-purple-500 to-blue-500 text-white font-bold">
                        {result.ranking}
                      </div>
                      <div className="flex-1">
                        <div className="flex items-center gap-2 mb-1">
                          <p className="font-medium text-white">{candidate?.headline || result.candidate_id}</p>
                          <Badge 
                            variant="secondary" 
                            className={
                              result.prediction_score >= 0.8 
                                ? 'bg-green-500/20 text-green-400 border-green-500/30'
                                : result.prediction_score >= 0.5
                                ? 'bg-yellow-500/20 text-yellow-400 border-yellow-500/30'
                                : 'bg-red-500/20 text-red-400 border-red-500/30'
                            }
                          >
                            {Math.round(result.prediction_score * 100)}% Match
                          </Badge>
                        </div>
                        <p className="text-sm text-muted-foreground">
                          {candidate?.current_title || 'No title'} • {candidate?.years_of_experience?.toFixed(1) || 0} years experience
                        </p>
                        <div className="flex gap-2 mt-2">
                          {candidate?.skills.slice(0, 3).map((skill) => (
                            <Badge key={skill.name} variant="outline" className="text-xs border-white/20">
                              {skill.name}
                            </Badge>
                          ))}
                        </div>
                      </div>
                      <div className="text-right">
                        <Link to={`/candidate/${result.candidate_id}`}>
                          <Button variant="ghost" size="sm" className="text-white hover:bg-white/10">
                            View Details
                          </Button>
                        </Link>
                      </div>
                    </div>
                  )
                })}
              </div>
            )}
          </CardContent>
        </Card>
      </motion.div>
    </div>
  )
}
