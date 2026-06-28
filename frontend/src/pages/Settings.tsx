import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Settings as SettingsIcon, Save, Bell, Shield, Database } from 'lucide-react'

export default function Settings() {
  return (
    <div className="space-y-8">
      {/* Header */}
      <div>
        <h1 className="text-4xl font-bold gradient-text mb-2">Settings</h1>
        <p className="text-muted-foreground">Configure your recruitment platform</p>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        {/* API Settings */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Database className="h-5 w-5 text-purple-400" />
                API Configuration
              </CardTitle>
              <CardDescription>
                Configure backend API connection
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div>
                <label className="text-sm font-medium text-white mb-2 block">API URL</label>
                <Input
                  placeholder="http://localhost:8000"
                  className="bg-white/5 border-white/10 text-white placeholder:text-muted-foreground"
                />
              </div>
              <div>
                <label className="text-sm font-medium text-white mb-2 block">API Key</label>
                <Input
                  type="password"
                  placeholder="Enter your API key"
                  className="bg-white/5 border-white/10 text-white placeholder:text-muted-foreground"
                />
              </div>
              <Button className="w-full bg-gradient-to-r from-purple-500 to-blue-500 hover:from-purple-600 hover:to-blue-600">
                <Save className="h-4 w-4 mr-2" />
                Save Configuration
              </Button>
            </CardContent>
          </Card>
        </motion.div>

        {/* Notification Settings */}
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.1 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Bell className="h-5 w-5 text-blue-400" />
                Notifications
              </CardTitle>
              <CardDescription>
                Manage notification preferences
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              {[
                'Email notifications for new candidates',
                'Push notifications for ranking updates',
                'Weekly analytics reports',
                'Alert for high-match candidates',
              ].map((setting, index) => (
                <div key={index} className="flex items-center justify-between p-3 rounded-lg bg-white/5">
                  <span className="text-sm text-white">{setting}</span>
                  <div className="h-6 w-11 rounded-full bg-purple-500/20 border border-purple-500/30 relative cursor-pointer">
                    <div className="absolute right-1 top-1 h-4 w-4 rounded-full bg-purple-500" />
                  </div>
                </div>
              ))}
            </CardContent>
          </Card>
        </motion.div>

        {/* Security Settings */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.2 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Shield className="h-5 w-5 text-green-400" />
                Security
              </CardTitle>
              <CardDescription>
                Manage security settings
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div>
                <label className="text-sm font-medium text-white mb-2 block">Change Password</label>
                <Input
                  type="password"
                  placeholder="New password"
                  className="bg-white/5 border-white/10 text-white placeholder:text-muted-foreground mb-2"
                />
                <Input
                  type="password"
                  placeholder="Confirm password"
                  className="bg-white/5 border-white/10 text-white placeholder:text-muted-foreground"
                />
              </div>
              <Button variant="outline" className="w-full border-white/20 hover:bg-white/10">
                Update Password
              </Button>
            </CardContent>
          </Card>
        </motion.div>

        {/* General Settings */}
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.3 }}
        >
          <Card className="gradient-border">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <SettingsIcon className="h-5 w-5 text-orange-400" />
                General
              </CardTitle>
              <CardDescription>
                General application settings
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div>
                <label className="text-sm font-medium text-white mb-2 block">Company Name</label>
                <Input
                  placeholder="Your company name"
                  className="bg-white/5 border-white/10 text-white placeholder:text-muted-foreground"
                />
              </div>
              <div>
                <label className="text-sm font-medium text-white mb-2 block">Default Job Location</label>
                <Input
                  placeholder="e.g., San Francisco, CA"
                  className="bg-white/5 border-white/10 text-white placeholder:text-muted-foreground"
                />
              </div>
              <Button className="w-full bg-gradient-to-r from-purple-500 to-blue-500 hover:from-purple-600 hover:to-blue-600">
                <Save className="h-4 w-4 mr-2" />
                Save Settings
              </Button>
            </CardContent>
          </Card>
        </motion.div>
      </div>
    </div>
  )
}
