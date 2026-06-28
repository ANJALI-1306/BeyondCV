import { useState } from 'react'
import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Brain, TrendingUp, TrendingDown, Search, Loader2 } from 'lucide-react'
import { useExplanation } from '@/hooks'
import { ExplanationResponse } from '@/types'

export default function Explainability() {
  const [candidateId, setCandidateId] = useState('')
  const [explanation, setExplanation] = useState<ExplanationResponse | null>(null)
  
  const { mutate: getExplanation, isPending } = useExplanation()

  const handleGenerate = () => {
    if (!candidateId.trim()) return
    
    getExplanation(
      {
        candidateId: candidateId,
        predictionScore: 0.5,
        ranking: undefined,
      },
      {
        onSuccess: (data) => {
          setExplanation(data)
        },
      }
    )
  }
  return (
    <div className="space-y-8">
      {/* Header */}
      <div>
        <h1 className="text-4xl font-bold gradient-text mb-2">Explainability</h1>
        <p className="text-muted-foreground">Understand AI ranking decisions with SHAP explanations</p>
      </div>

      {/* Search Candidate */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <Card className="gradient-border">
          <CardHeader>
            <CardTitle>Search Candidate</CardTitle>
            <CardDescription>
              Enter candidate ID to view SHAP explanation
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="flex gap-4">
              <div className="flex-1 relative">
                <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
                <Input
                  placeholder="Enter candidate ID..."
                  value={candidateId}
                  onChange={(e) => setCandidateId(e.target.value)}
                  className="pl-10 bg-white/5 border-white/10 text-white placeholder:text-muted-foreground"
                />
              </div>
              <Button 
                className="bg-gradient-to-r from-purple-500 to-blue-500 hover:from-purple-600 hover:to-blue-600"
                onClick={handleGenerate}
                disabled={isPending || !candidateId.trim()}
              >
                {isPending ? (
                  <>
                    <Loader2 className="h-4 w-4 mr-2 animate-spin" />
                    Loading...
                  </>
                ) : (
                  <>
                    <Brain className="h-4 w-4 mr-2" />
                    Generate Explanation
                  </>
                )}
              </Button>
            </div>
          </CardContent>
        </Card>
      </motion.div>

      {/* Explanation Results */}
      <div className="grid gap-6 lg:grid-cols-2">
        {/* Positive Features */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.1 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <TrendingUp className="h-5 w-5 text-green-400" />
                Positive Factors
              </CardTitle>
              <CardDescription>
                Features that contributed positively to the ranking
              </CardDescription>
            </CardHeader>
            <CardContent>
              {explanation?.top_features && explanation.top_features.length > 0 ? (
                <div className="space-y-4">
                  {explanation.top_features.map((feature, index) => (
                    <div key={index} className="p-3 rounded-lg bg-white/5">
                      <div className="flex items-center justify-between">
                        <span className="text-sm text-white">{feature.feature}</span>
                        <span className="text-xs text-green-400">{feature.importance.toFixed(3)}</span>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="text-center py-8 text-muted-foreground">
                  <p>No positive factors available</p>
                </div>
              )}
            </CardContent>
          </Card>
        </motion.div>

        {/* Negative Features */}
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.2 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <TrendingDown className="h-5 w-5 text-red-400" />
                Negative Factors
              </CardTitle>
              <CardDescription>
                Features that negatively impacted the ranking
              </CardDescription>
            </CardHeader>
            <CardContent>
              {explanation?.negative_features && explanation.negative_features.length > 0 ? (
                <div className="space-y-4">
                  {explanation.negative_features.map((feature, index) => (
                    <div key={index} className="p-3 rounded-lg bg-white/5">
                      <div className="flex items-center justify-between">
                        <span className="text-sm text-white">{feature.feature}</span>
                        <span className="text-xs text-red-400">{feature.importance.toFixed(3)}</span>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="text-center py-8 text-muted-foreground">
                  <p>No negative factors available</p>
                </div>
              )}
            </CardContent>
          </Card>
        </motion.div>
      </div>

      {/* Textual Explanation */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.3 }}
      >
        <Card className="gradient-border">
          <CardHeader>
            <CardTitle>AI Explanation</CardTitle>
            <CardDescription>
              Natural language explanation of the ranking decision
            </CardDescription>
          </CardHeader>
          <CardContent>
            {explanation?.textual_explanation ? (
              <div className="p-4 rounded-lg bg-white/5 border border-white/10">
                <p className="text-sm text-muted-foreground leading-relaxed whitespace-pre-wrap">
                  {explanation.textual_explanation}
                </p>
              </div>
            ) : (
              <div className="text-center py-8 text-muted-foreground">
                <p>No textual explanation available</p>
              </div>
            )}
          </CardContent>
        </Card>
      </motion.div>
    </div>
  )
}
