import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { BarChart3, Users, TrendingUp, Award, PieChart, Activity, Loader2 } from 'lucide-react'
import { useAnalytics } from '@/hooks'

export default function Analytics() {
  const { data: analytics, isLoading, error } = useAnalytics()

  if (isLoading) {
    return (
      <div className="space-y-8">
        <div>
          <h1 className="text-4xl font-bold gradient-text mb-2">Analytics</h1>
          <p className="text-muted-foreground">Loading analytics data...</p>
        </div>
        <div className="flex items-center justify-center py-12">
          <Loader2 className="h-8 w-8 animate-spin text-muted-foreground" />
        </div>
      </div>
    )
  }

  if (error || !analytics) {
    return (
      <div className="space-y-8">
        <div>
          <h1 className="text-4xl font-bold gradient-text mb-2">Analytics</h1>
          <p className="text-muted-foreground">Error loading analytics data</p>
        </div>
      </div>
    )
  }

  const stats = [
    { title: 'Total Candidates', value: analytics.total_candidates.toString(), icon: Users, color: 'from-blue-500 to-cyan-500' },
    { title: 'Avg. Match Score', value: `${(analytics.average_score * 100).toFixed(1)}%`, icon: TrendingUp, color: 'from-green-500 to-emerald-500' },
    { title: 'Placements', value: analytics.hiring_funnel.hired.toString(), icon: Award, color: 'from-purple-500 to-pink-500' },
    { title: 'Active Jobs', value: '0', icon: BarChart3, color: 'from-orange-500 to-red-500' },
  ]

  const hiringFunnel = [
    { stage: 'Total Candidates', count: analytics.hiring_funnel.total_candidates, percentage: 100 },
    { stage: 'Screened', count: analytics.hiring_funnel.screened, percentage: Math.round((analytics.hiring_funnel.screened / analytics.hiring_funnel.total_candidates) * 100) },
    { stage: 'Interviewed', count: analytics.hiring_funnel.interviewed, percentage: Math.round((analytics.hiring_funnel.interviewed / analytics.hiring_funnel.total_candidates) * 100) },
    { stage: 'Offered', count: analytics.hiring_funnel.offered, percentage: Math.round((analytics.hiring_funnel.offered / analytics.hiring_funnel.total_candidates) * 100) },
    { stage: 'Hired', count: analytics.hiring_funnel.hired, percentage: Math.round((analytics.hiring_funnel.hired / analytics.hiring_funnel.total_candidates) * 100) },
  ]

  const scoreDistribution = [
    { category: 'High Match (80%+)', count: analytics.distribution.high, color: 'from-green-500 to-emerald-500' },
    { category: 'Medium Match (50-80%)', count: analytics.distribution.medium, color: 'from-blue-500 to-cyan-500' },
    { category: 'Low Match (<50%)', count: analytics.distribution.low, color: 'from-red-500 to-orange-500' },
  ]

  return (
    <div className="space-y-8">
      {/* Header */}
      <div>
        <h1 className="text-4xl font-bold gradient-text mb-2">Analytics</h1>
        <p className="text-muted-foreground">Recruitment analytics and insights</p>
      </div>

      {/* Stats Overview */}
      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-4">
        {stats.map((stat, index) => (
          <motion.div
            key={stat.title}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: index * 0.1 }}
          >
            <Card className="gradient-border">
              <CardContent className="p-6">
                <div className={`flex h-12 w-12 items-center justify-center rounded-lg bg-gradient-to-br ${stat.color} mb-4`}>
                  <stat.icon className="h-6 w-6 text-white" />
                </div>
                <p className="text-2xl font-bold text-white">{stat.value}</p>
                <p className="text-sm text-muted-foreground">{stat.title}</p>
              </CardContent>
            </Card>
          </motion.div>
        ))}
      </div>

      {/* Charts Grid */}
      <div className="grid gap-6 lg:grid-cols-2">
        {/* Hiring Funnel */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.3 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Activity className="h-5 w-5 text-purple-400" />
                Hiring Funnel
              </CardTitle>
              <CardDescription>
                Candidate progression through hiring stages
              </CardDescription>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                {hiringFunnel.map((item) => (
                  <div key={item.stage} className="space-y-2">
                    <div className="flex items-center justify-between">
                      <span className="text-sm font-medium text-white">{item.stage}</span>
                      <span className="text-sm text-muted-foreground">{item.count} ({item.percentage}%)</span>
                    </div>
                    <div className="h-3 rounded-full bg-white/10 overflow-hidden">
                      <div 
                        className="h-full bg-gradient-to-r from-purple-500 to-blue-500 transition-all"
                        style={{ width: `${item.percentage}%` }}
                      />
                    </div>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        </motion.div>

        {/* Score Distribution */}
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.4 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <PieChart className="h-5 w-5 text-blue-400" />
                Score Distribution
              </CardTitle>
              <CardDescription>
                Distribution of candidate match scores
              </CardDescription>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                {scoreDistribution.map((item) => (
                  <div key={item.category} className="space-y-2">
                    <div className="flex items-center justify-between">
                      <span className="text-sm font-medium text-white">{item.category}</span>
                      <span className="text-sm text-muted-foreground">{item.count}</span>
                    </div>
                    <div className="h-3 rounded-full bg-white/10 overflow-hidden">
                      <div 
                        className={`h-full bg-gradient-to-r ${item.color} transition-all`}
                        style={{ width: `${(item.count / analytics.total_candidates) * 100}%` }}
                      />
                    </div>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        </motion.div>
      </div>

      {/* Top Skills */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.5 }}
      >
        <Card className="gradient-border">
          <CardHeader>
            <CardTitle>Top Skills in Demand</CardTitle>
            <CardDescription>
              Most requested skills across all job descriptions
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
              {analytics.top_skills.slice(0, 6).map((skill: any, index: number) => (
                <div key={skill.skill} className="flex items-center gap-3 p-3 rounded-lg bg-white/5">
                  <div className="flex h-8 w-8 items-center justify-center rounded-full bg-gradient-to-br from-purple-500 to-blue-500 text-sm font-bold text-white">
                    {index + 1}
                  </div>
                  <div className="flex-1">
                    <span className="font-medium text-white">{skill.skill}</span>
                    <span className="text-sm text-muted-foreground ml-2">({skill.count})</span>
                  </div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      </motion.div>
    </div>
  )
}
