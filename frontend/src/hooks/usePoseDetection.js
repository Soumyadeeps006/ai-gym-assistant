import { useState, useEffect } from 'react'
import { workoutService } from '../services/workoutService'

export const usePoseDetection = (sessionId, captureFrame) => {
  const [repCount, setRepCount] = useState(0)
  const [feedback, setFeedback] = useState('')
  const [isProcessing, setIsProcessing] = useState(false)

  useEffect(() => {
    if (!sessionId) return

    const interval = setInterval(async () => {
      if (isProcessing) return

      setIsProcessing(true)
      try {
        const frame = await captureFrame()
        if (frame) {
          const result = await workoutService.processFrame(sessionId, frame)
          setRepCount(result.reps || 0)
          setFeedback(result.feedback || '')
        }
      } catch (error) {
        console.error('Error processing frame:', error)
      } finally {
        setIsProcessing(false)
      }
    }, 500) // Process every 500ms

    return () => clearInterval(interval)
  }, [sessionId, captureFrame, isProcessing])

  return { repCount, feedback }
}