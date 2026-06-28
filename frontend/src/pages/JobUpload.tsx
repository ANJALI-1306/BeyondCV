import { useState, useRef } from 'react'
import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Upload, FileText, CheckCircle, Loader2 } from 'lucide-react'
import { useUploadJob } from '@/hooks'
import { JobResponse } from '@/types'

export default function JobUpload() {
  const [selectedFile, setSelectedFile] = useState<File | null>(null)
  const [parsedJob, setParsedJob] = useState<JobResponse | null>(null)
  const fileInputRef = useRef<HTMLInputElement>(null)
  const uploadJob = useUploadJob()

  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (file) {
      setSelectedFile(file)
    }
  }

  const handleUpload = async () => {
    if (!selectedFile) return
    
    try {
      const result = await uploadJob.mutateAsync(selectedFile)
      setParsedJob(result)
    } catch (error) {
      console.error('Upload failed:', error)
    }
  }

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault()
    const file = e.dataTransfer.files?.[0]
    if (file) {
      setSelectedFile(file)
    }
  }

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault()
  }

  return (
    <div className="space-y-8">
      {/* Header */}
      <div>
        <h1 className="text-4xl font-bold gradient-text mb-2">Job Upload</h1>
        <p className="text-muted-foreground">Upload and parse job descriptions</p>
      </div>

      {/* Upload Section */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <Card className="gradient-border">
          <CardHeader>
            <CardTitle>Upload Job Description</CardTitle>
            <CardDescription>
              Upload a job description file (PDF, DOCX, or TXT)
            </CardDescription>
          </CardHeader>
          <CardContent className="space-y-6">
            {/* Drag and Drop */}
            <div 
              className="border-2 border-dashed border-white/20 rounded-lg p-12 text-center hover:border-purple-500/50 transition-colors cursor-pointer"
              onClick={() => fileInputRef.current?.click()}
              onDrop={handleDrop}
              onDragOver={handleDragOver}
            >
              <Upload className="h-12 w-12 mx-auto mb-4 text-muted-foreground" />
              <p className="text-lg font-medium text-white mb-2">
                Drag and drop your job description here
              </p>
              <p className="text-sm text-muted-foreground mb-4">
                Supports PDF, DOCX, and TXT files
              </p>
              <input
                ref={fileInputRef}
                type="file"
                accept=".pdf,.docx,.txt"
                onChange={handleFileSelect}
                className="hidden"
              />
              <Button variant="outline" className="border-white/20 hover:bg-white/10">
                Browse Files
              </Button>
            </div>

            {/* Selected File */}
            {selectedFile && (
              <div className="flex items-center gap-2 text-sm text-muted-foreground">
                <CheckCircle className="h-4 w-4 text-green-400" />
                {selectedFile.name}
              </div>
            )}

            {/* Submit Button */}
            <Button 
              className="w-full bg-gradient-to-r from-purple-500 to-blue-500 hover:from-purple-600 hover:to-blue-600"
              onClick={handleUpload}
              disabled={!selectedFile || uploadJob.isPending}
            >
              {uploadJob.isPending ? (
                <>
                  <Loader2 className="h-4 w-4 mr-2 animate-spin" />
                  Parsing...
                </>
              ) : (
                <>
                  <FileText className="h-4 w-4 mr-2" />
                  Parse Job Description
                </>
              )}
            </Button>
          </CardContent>
        </Card>
      </motion.div>

      {/* Parsed Result Preview */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.2 }}
      >
        <Card className="gradient-border">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <CheckCircle className="h-5 w-5 text-green-400" />
              Parsed Result
            </CardTitle>
            <CardDescription>
              Job description will be parsed and displayed here
            </CardDescription>
          </CardHeader>
          <CardContent>
            {parsedJob === null ? (
              <div className="h-[200px] flex items-center justify-center text-muted-foreground">
                <p>Upload a job description to see the parsed result</p>
              </div>
            ) : (
              <div className="space-y-4">
                <div className="flex items-center gap-2">
                  <CheckCircle className="h-5 w-5 text-green-400" />
                  <p className="font-medium text-white">Job Parsed Successfully</p>
                </div>
                <div className="space-y-2">
                  <div>
                    <p className="text-sm text-muted-foreground">Title</p>
                    <p className="text-white">{parsedJob.title || 'Not specified'}</p>
                  </div>
                  {parsedJob.company && (
                    <div>
                      <p className="text-sm text-muted-foreground">Company</p>
                      <p className="text-white">{parsedJob.company}</p>
                    </div>
                  )}
                  {parsedJob.location && (
                    <div>
                      <p className="text-sm text-muted-foreground">Location</p>
                      <p className="text-white">{parsedJob.location}</p>
                    </div>
                  )}
                  {parsedJob.required_skills && parsedJob.required_skills.length > 0 && (
                    <div>
                      <p className="text-sm text-muted-foreground mb-2">Required Skills</p>
                      <div className="flex flex-wrap gap-2">
                        {parsedJob.required_skills.map((skill) => (
                          <span key={skill} className="px-2 py-1 rounded bg-purple-500/20 text-purple-400 text-sm">
                            {skill}
                          </span>
                        ))}
                      </div>
                    </div>
                  )}
                  {parsedJob.preferred_skills && parsedJob.preferred_skills.length > 0 && (
                    <div>
                      <p className="text-sm text-muted-foreground mb-2">Preferred Skills</p>
                      <div className="flex flex-wrap gap-2">
                        {parsedJob.preferred_skills.map((skill) => (
                          <span key={skill} className="px-2 py-1 rounded bg-blue-500/20 text-blue-400 text-sm">
                            {skill}
                          </span>
                        ))}
                      </div>
                    </div>
                  )}
                  {parsedJob.soft_skills && parsedJob.soft_skills.length > 0 && (
                    <div>
                      <p className="text-sm text-muted-foreground mb-2">Soft Skills</p>
                      <div className="flex flex-wrap gap-2">
                        {parsedJob.soft_skills.map((skill) => (
                          <span key={skill} className="px-2 py-1 rounded bg-green-500/20 text-green-400 text-sm">
                            {skill}
                          </span>
                        ))}
                      </div>
                    </div>
                  )}
                  {parsedJob.experience_required && (
                    <div>
                      <p className="text-sm text-muted-foreground">Required Experience</p>
                      <p className="text-white">{parsedJob.experience_required} years</p>
                    </div>
                  )}
                </div>
              </div>
            )}
          </CardContent>
        </Card>
      </motion.div>
    </div>
  )
}
