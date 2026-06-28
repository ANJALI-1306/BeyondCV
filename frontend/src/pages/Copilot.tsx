import { useState } from 'react'
import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Textarea } from '@/components/ui/textarea'
import { MessageSquare, Send, Sparkles, User, Bot, Loader2 } from 'lucide-react'
import { useCopilot } from '@/hooks'

interface Message {
  role: 'user' | 'bot'
  content: string
}

export default function Copilot() {
  const [messages, setMessages] = useState<Message[]>([
    {
      role: 'bot',
      content: 'Hello! I\'m your AI recruitment assistant. Ask me anything about candidates, job requirements, or recruitment insights.',
    },
  ])
  const [input, setInput] = useState('')
  
  const copilot = useCopilot()

  const handleSend = async () => {
    if (!input.trim()) return
    
    const userMessage = input
    setMessages(prev => [...prev, { role: 'user', content: userMessage }])
    setInput('')
    
    try {
      const response = await copilot.mutateAsync({
        question: userMessage,
        candidate_ids: [],
        context: {},
      })
      setMessages(prev => [...prev, { role: 'bot', content: response.answer }])
    } catch (error) {
      console.error('Copilot error:', error)
      setMessages(prev => [...prev, { role: 'bot', content: 'Sorry, I encountered an error. Please try again.' }])
    }
  }
  return (
    <div className="space-y-8">
      {/* Header */}
      <div>
        <h1 className="text-4xl font-bold gradient-text mb-2">AI Copilot</h1>
        <p className="text-muted-foreground">Your AI-powered recruitment assistant</p>
      </div>

      {/* Chat Interface */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <Card className="gradient-border h-[600px] flex flex-col">
          <CardHeader className="border-b border-white/10">
            <CardTitle className="flex items-center gap-2">
              <Sparkles className="h-5 w-5 text-purple-400" />
              Recruitment Copilot
            </CardTitle>
            <CardDescription>
              Ask questions about candidates, job requirements, or get recruitment insights
            </CardDescription>
          </CardHeader>
          
          <CardContent className="flex-1 flex flex-col p-6">
            {/* Messages */}
            <div className="flex-1 space-y-4 overflow-y-auto mb-4">
              {messages.map((message, index) => (
                <div key={index} className="flex items-start gap-3">
                  {message.role === 'user' ? (
                    <>
                      <div className="flex h-8 w-8 items-center justify-center rounded-full bg-gradient-to-br from-purple-500 to-blue-500">
                        <User className="h-4 w-4 text-white" />
                      </div>
                      <div className="rounded-lg bg-white/10 p-3 max-w-[70%]">
                        <p className="text-sm text-white">{message.content}</p>
                      </div>
                    </>
                  ) : (
                    <>
                      <div className="flex h-8 w-8 items-center justify-center rounded-full bg-gradient-to-br from-green-500 to-emerald-500">
                        <Bot className="h-4 w-4 text-white" />
                      </div>
                      <div className="rounded-lg bg-white/5 p-3 max-w-[70%] border border-white/10">
                        <p className="text-sm text-muted-foreground whitespace-pre-wrap">{message.content}</p>
                      </div>
                    </>
                  )}
                </div>
              ))}
              {copilot.isPending && (
                <div className="flex items-start gap-3">
                  <div className="flex h-8 w-8 items-center justify-center rounded-full bg-gradient-to-br from-green-500 to-emerald-500">
                    <Loader2 className="h-4 w-4 text-white animate-spin" />
                  </div>
                  <div className="rounded-lg bg-white/5 p-3 max-w-[70%] border border-white/10">
                    <p className="text-sm text-muted-foreground">Thinking...</p>
                  </div>
                </div>
              )}
            </div>

            {/* Input */}
            <div className="flex gap-3">
              <Textarea
                placeholder="Ask a question about candidates or recruitment..."
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyDown={(e) => e.key === 'Enter' && !e.shiftKey && (e.preventDefault(), handleSend())}
                className="min-h-[60px] flex-1 bg-white/5 border-white/10 text-white placeholder:text-muted-foreground resize-none"
              />
              <Button 
                className="bg-gradient-to-r from-purple-500 to-blue-500 hover:from-purple-600 hover:to-blue-600 h-[60px] px-6"
                onClick={handleSend}
                disabled={copilot.isPending || !input.trim()}
              >
                <Send className="h-4 w-4" />
              </Button>
            </div>
          </CardContent>
        </Card>
      </motion.div>

      {/* Suggested Questions */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.2 }}
      >
        <Card className="gradient-border">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <MessageSquare className="h-5 w-5 text-blue-400" />
              Suggested Questions
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="flex flex-wrap gap-2">
              {[
                'Why is candidate X ranked higher?',
                'What skills are missing from candidate Y?',
                'Analyze career fit for candidate Z',
                'What are the top skills across all candidates?',
                'Compare candidates A and B',
              ].map((question) => (
                <Button
                  key={question}
                  variant="outline"
                  size="sm"
                  className="border-white/20 hover:bg-white/10 text-sm"
                >
                  {question}
                </Button>
              ))}
            </div>
          </CardContent>
        </Card>
      </motion.div>
    </div>
  )
}
