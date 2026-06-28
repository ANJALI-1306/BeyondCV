import { useState, useRef } from 'react'
import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Upload, FileText, CheckCircle, User, Loader2 } from 'lucide-react'
import { useUploadResume, useCandidates } from '@/hooks'
import { Candidate } from '@/types'

export default function ResumeUpload() {
  const [selectedFiles, setSelectedFiles] = useState<File[]>([])
  const [parsedCandidates, setParsedCandidates] = useState<Candidate[]>([])
  const fileInputRef = useRef<HTMLInputElement>(null)
  
  const uploadResume = useUploadResume()
  const { data: candidates } = useCandidates()

  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = Array.from(e.target.files || [])
    setSelectedFiles(files)
  }

  const handleUpload = async () => {
    for (const file of selectedFiles) {
      try {
        const result = await uploadResume.mutateAsync(file)
        setParsedCandidates(prev => [...prev, result])
      } catch (error) {
        console.error('Upload failed:', error)
      }
    }
    setSelectedFiles([])
  }
  return (
    <div className="space-y-8">
      {/* Header */}
      <div>
        <h1 className="text-4xl font-bold gradient-text mb-2">Resume Upload</h1>
        <p className="text-muted-foreground">Upload and parse candidate resumes</p>
      </div>

      {/* Upload Section */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <Card className="gradient-border">
          <CardHeader>
            <CardTitle>Upload Resume</CardTitle>
            <CardDescription>
              Upload candidate resume files for parsing
            </CardDescription>
          </CardHeader>
          <CardContent className="space-y-6">
            {/* Drag and Drop */}
            <div 
              className="border-2 border-dashed border-white/20 rounded-lg p-12 text-center hover:border-purple-500/50 transition-colors cursor-pointer"
              onClick={() => fileInputRef.current?.click()}
            >
              <Upload className="h-12 w-12 mx-auto mb-4 text-muted-foreground" />
              <p className="text-lg font-medium text-white mb-2">
                Drag and drop resume files here
              </p>
              <p className="text-sm text-muted-foreground mb-4">
                Supports PDF, DOCX, and TXT files
              </p>
              <input
                ref={fileInputRef}
                type="file"
                multiple
                accept=".pdf,.docx,.txt"
                onChange={handleFileSelect}
                className="hidden"
              />
              <Button variant="outline" className="border-white/20 hover:bg-white/10">
                Browse Files
              </Button>
            </div>

            {/* Selected Files */}
            {selectedFiles.length > 0 && (
              <div className="space-y-2">
                <p className="text-sm font-medium text-white">Selected Files:</p>
                {selectedFiles.map((file, index) => (
                  <div key={index} className="flex items-center gap-2 text-sm text-muted-foreground">
                    <CheckCircle className="h-4 w-4 text-green-400" />
                    {file.name}
                  </div>
                ))}
              </div>
            )}

            {/* Submit Button */}
            <Button 
              className="w-full bg-gradient-to-r from-purple-500 to-blue-500 hover:from-purple-600 hover:to-blue-600"
              onClick={handleUpload}
              disabled={selectedFiles.length === 0 || uploadResume.isPending}
            >
              {uploadResume.isPending ? (
                <>
                  <Loader2 className="h-4 w-4 mr-2 animate-spin" />
                  Parsing...
                </>
              ) : (
                <>
                  <FileText className="h-4 w-4 mr-2" />
                  Parse Resumes
                </>
              )}
            </Button>
          </CardContent>
        </Card>
      </motion.div>

      {/* Parsed Results */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.2 }}
      >
        <Card className="gradient-border">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <User className="h-5 w-5 text-blue-400" />
              Parsed Candidates
            </CardTitle>
            <CardDescription>
              Parsed candidate profiles will appear here
            </CardDescription>
          </CardHeader>
          <CardContent>
            {parsedCandidates.length === 0 ? (
              <div className="h-[200px] flex items-center justify-center text-muted-foreground">
                <p>Upload resumes to see parsed candidate profiles</p>
              </div>
            ) : (
              <div className="space-y-4">
                {parsedCandidates.map((candidate) => (
                  <div
                    key={candidate.candidate_id}
                    className="flex items-center gap-4 p-4 rounded-lg bg-white/5 hover:bg-white/10 transition-colors"
                  >
                    <div className="flex h-12 w-12 items-center justify-center rounded-full bg-gradient-to-br from-purple-500 to-blue-500 text-white font-bold">
                      {candidate.headline?.charAt(0) || "C"}
                    </div>
                    <div className="flex-1">
                      <p className="font-medium text-white">{candidate.headline || "Unknown Candidate"}</p>
                      <p className="text-sm text-muted-foreground">{candidate.current_title || 'No title'}</p>
                      <p className="text-xs text-muted-foreground">{candidate.skills.length} skills • {candidate.years_of_experience} years experience</p>
                    </div>
                    <CheckCircle className="h-5 w-5 text-green-400" />
                  </div>
                ))}
              </div>
            )}
          </CardContent>
        </Card>
      </motion.div>
    </div>
  )
}
