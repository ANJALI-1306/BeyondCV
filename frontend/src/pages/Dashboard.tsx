import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Users, FileText, TrendingUp, Award, Sparkles, BarChart3 } from 'lucide-react'
import { useAnalytics } from '@/hooks/useAnalytics'

export default function Dashboard() {
  const { data: analytics, isLoading, error } = useAnalytics()

  const stats = [
    {
      title: 'Total Candidates',
      value: analytics?.total_candidates?.toLocaleString() || '0',
      change: '+12%',
      icon: Users,
      color: 'from-blue-500 to-cyan-500',
    },
    {
      title: 'Avg. Match Score',
      value: `${Math.round((analytics?.average_score || 0) * 100)}%`,
      change: '+3%',
      icon: TrendingUp,
      color: 'from-green-500 to-emerald-500',
    },
    {
      title: 'Placements',
      value: analytics?.hiring_funnel?.hired?.toLocaleString() || '0',
      change: '+8%',
      icon: Award,
      color: 'from-orange-500 to-red-500',
    },
    {
      title: 'Interviewed',
      value: analytics?.hiring_funnel?.interviewed?.toLocaleString() || '0',
      change: '+5%',
      icon: FileText,
      color: 'from-purple-500 to-pink-500',
    },
  ]

  if (isLoading) {
    return (
      <div className="space-y-8">
        <div>
          <h1 className="text-4xl font-bold gradient-text mb-2">Dashboard</h1>
          <p className="text-muted-foreground">Loading analytics...</p>
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="space-y-8">
        <div>
          <h1 className="text-4xl font-bold gradient-text mb-2">Dashboard</h1>
          <p className="text-muted-foreground">Error loading analytics. Please try again.</p>
        </div>
      </div>
    )
  }
  return (
    <div className="space-y-8">
      {/* Header */}
      <div>
        <h1 className="text-4xl font-bold gradient-text mb-2">Dashboard</h1>
        <p className="text-muted-foreground">Welcome back! Here's what's happening today.</p>
      </div>

      {/* Stats Grid */}
      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-4">
        {stats.map((stat, index) => (
          <motion.div
            key={stat.title}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: index * 0.1 }}
          >
            <Card className="gradient-border overflow-hidden">
              <CardHeader className="pb-3">
                <div className="flex items-center justify-between">
                  <CardTitle className="text-sm font-medium text-muted-foreground">
                    {stat.title}
                  </CardTitle>
                  <div className={`flex h-10 w-10 items-center justify-center rounded-lg bg-gradient-to-br ${stat.color}`}>
                    <stat.icon className="h-5 w-5 text-white" />
                  </div>
                </div>
              </CardHeader>
              <CardContent>
                <div className="flex items-baseline gap-2">
                  <span className="text-3xl font-bold text-white">{stat.value}</span>
                  <span className="text-sm text-green-400">{stat.change}</span>
                </div>
              </CardContent>
            </Card>
          </motion.div>
        ))}
      </div>

      {/* Charts Section */}
      <div className="grid gap-6 lg:grid-cols-2">
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.3 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <BarChart3 className="h-5 w-5 text-purple-400" />
                Ranking Distribution
              </CardTitle>
              <CardDescription>
                Distribution of candidate match scores
              </CardDescription>
            </CardHeader>
            <CardContent>
              <div className="h-[300px] flex items-center justify-center text-muted-foreground">
                <div className="text-center">
                  <Sparkles className="h-12 w-12 mx-auto mb-4 text-purple-400 animate-pulse" />
                  <p>Chart will be populated with real data</p>
                  <p className="text-sm mt-2">Connect to backend API</p>
                </div>
              </div>
            </CardContent>
          </Card>
        </motion.div>

        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.4 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Award className="h-5 w-5 text-blue-400" />
                Top Skills
              </CardTitle>
              <CardDescription>
                Most in-demand skills this month
              </CardDescription>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                {analytics?.top_skills?.slice(0, 5).map((skill: any, index: number) => (
                  <div key={skill.skill} className="flex items-center gap-4">
                    <div className="flex h-8 w-8 items-center justify-center rounded-full bg-gradient-to-br from-purple-500 to-blue-500 text-sm font-bold text-white">
                      {index + 1}
                    </div>
                    <div className="flex-1">
                      <div className="flex items-center justify-between mb-1">
                        <span className="text-sm font-medium text-white">{skill.skill}</span>
                        <span className="text-xs text-muted-foreground">{skill.count}</span>
                      </div>
                      <div className="h-2 rounded-full bg-white/10 overflow-hidden">
                        <div 
                          className="h-full bg-gradient-to-r from-purple-500 to-blue-500 transition-all"
                          style={{ width: `${Math.min((skill.count / analytics.total_candidates) * 100, 100)}%` }}
                        />
                      </div>
                    </div>
                  </div>
                )) || <p className="text-sm text-muted-foreground">No skills data available</p>}
              </div>
            </CardContent>
          </Card>
        </motion.div>
      </div>

      {/* Recent Activity */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.5 }}
      >
        <Card className="gradient-border">
          <CardHeader>
            <CardTitle>Recent Rankings</CardTitle>
            <CardDescription>
              Latest candidate ranking results
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {[1, 2, 3, 4, 5].map((i) => (
                <div key={i} className="flex items-center gap-4 p-4 rounded-lg bg-white/5 hover:bg-white/10 transition-colors">
                  <div className="flex h-12 w-12 items-center justify-center rounded-full bg-gradient-to-br from-purple-500 to-blue-500 text-white font-bold">
                    {i}
                  </div>
                  <div className="flex-1">
                    <p className="font-medium text-white">Candidate {i}</p>
                    <p className="text-sm text-muted-foreground">Senior Software Engineer</p>
                  </div>
                  <div className="text-right">
                    <p className="text-lg font-bold text-green-400">{95 - i * 3}%</p>
                    <p className="text-xs text-muted-foreground">Match Score</p>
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
