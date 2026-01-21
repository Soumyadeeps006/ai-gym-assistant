from typing import Dict
import re

class SentimentAnalyzer:
    def __init__(self):
        # Positive keywords
        self.positive_words = {
            'great', 'awesome', 'excellent', 'good', 'amazing', 'love', 'happy',
            'motivated', 'excited', 'energized', 'strong', 'powerful', 'best',
            'fantastic', 'wonderful', 'brilliant', 'perfect', 'proud', 'accomplished'
        }
        
        # Negative keywords
        self.negative_words = {
            'bad', 'terrible', 'awful', 'horrible', 'tired', 'exhausted', 'weak',
            'unmotivated', 'lazy', 'depressed', 'sad', 'painful', 'sore', 'difficult',
            'hard', 'struggling', 'can\'t', 'quit', 'give up', 'frustrated', 'annoyed'
        }
        
        # Motivation keywords
        self.motivation_words = {
            'goal', 'target', 'achieve', 'improve', 'progress', 'challenge',
            'determined', 'committed', 'focused', 'dedicated', 'push', 'train'
        }
    
    def analyze(self, text: str) -> Dict:
        try:
            text_lower = text.lower()
            
            # Count positive and negative words
            positive_count = sum(1 for word in self.positive_words if word in text_lower)
            negative_count = sum(1 for word in self.negative_words if word in text_lower)
            motivation_count = sum(1 for word in self.motivation_words if word in text_lower)
            
            # Calculate sentiment score (-1 to 1)
            total_words = len(text_lower.split())
            if total_words == 0:
                return self._neutral_response()
            
            sentiment_score = (positive_count - negative_count) / max(total_words, 1)
            sentiment_score = max(-1, min(1, sentiment_score * 10))  # Normalize
            
            # Determine sentiment category
            if sentiment_score > 0.3:
                sentiment = 'positive'
                emoji = '😊'
            elif sentiment_score < -0.3:
                sentiment = 'negative'
                emoji = '😔'
            else:
                sentiment = 'neutral'
                emoji = '😐'
            
            # Calculate motivation level
            motivation_score = motivation_count / max(total_words, 1)
            motivation_score = min(1, motivation_score * 20)  # Normalize
            
            if motivation_score > 0.5:
                motivation_level = 'high'
            elif motivation_score > 0.2:
                motivation_level = 'medium'
            else:
                motivation_level = 'low'
            
            # Generate response suggestion
            response_suggestion = self._get_response_suggestion(sentiment, motivation_level)
            
            return {
                'sentiment': sentiment,
                'sentiment_score': round(sentiment_score, 2),
                'motivation_level': motivation_level,
                'motivation_score': round(motivation_score, 2),
                'emoji': emoji,
                'response_suggestion': response_suggestion,
                'analysis': {
                    'positive_words_found': positive_count,
                    'negative_words_found': negative_count,
                    'motivation_words_found': motivation_count
                }
            }
        except Exception as e:
            print(f"Error analyzing sentiment: {e}")
            return self._neutral_response()
    
    def _neutral_response(self) -> Dict:
        return {
            'sentiment': 'neutral',
            'sentiment_score': 0,
            'motivation_level': 'medium',
            'motivation_score': 0.5,
            'emoji': '😐',
            'response_suggestion': 'How can I help you with your fitness journey today?',
            'analysis': {
                'positive_words_found': 0,
                'negative_words_found': 0,
                'motivation_words_found': 0
            }
        }
    
    def _get_response_suggestion(self, sentiment: str, motivation: str) -> str:
        responses = {
            ('positive', 'high'): "That's the spirit! Your motivation is inspiring. Keep crushing those goals!",
            ('positive', 'medium'): "Great attitude! You're on the right track. What's your next fitness goal?",
            ('positive', 'low'): "I can sense your positive energy! Let's channel that into an amazing workout plan.",
            ('neutral', 'high'): "I see you're focused on your goals. Let me help you create a plan to achieve them!",
            ('neutral', 'medium'): "How can I support your fitness journey today?",
            ('neutral', 'low'): "I'm here to help! What aspect of fitness would you like to work on?",
            ('negative', 'high'): "I hear you're facing challenges, but your determination shows through. Let's tackle this together!",
            ('negative', 'medium'): "Having a tough time? That's okay - progress isn't always linear. How can I help you get back on track?",
            ('negative', 'low'): "I understand things are difficult right now. Remember, small steps forward are still progress. What can I do to support you?"
        }
        
        return responses.get((sentiment, motivation), "How can I assist you with your fitness goals?")
    
    def get_motivational_message(self, sentiment: str) -> str:
        messages = {
            'positive': [
                "Your positive energy is contagious! Keep it up!",
                "You're doing amazing! This momentum will carry you far.",
                "Love your enthusiasm! Let's channel this energy into results."
            ],
            'negative': [
                "Every champion was once a contender who refused to give up.",
                "Tough days build strong people. You've got this!",
                "The only bad workout is the one that didn't happen. You're already winning by showing up.",
                "Remember why you started. That reason still matters."
            ],
            'neutral': [
                "Consistency beats intensity. Keep showing up!",
                "Small daily improvements lead to stunning results.",
                "You don't have to be great to start, but you have to start to be great."
            ]
        }
        
        import random
        return random.choice(messages.get(sentiment, messages['neutral']))
    
    def analyze_progress_mood(self, recent_scores: list) -> Dict:
        try:
            if not recent_scores or len(recent_scores) < 2:
                return {
                    'trend': 'insufficient_data',
                    'message': 'Need more workout data to analyze trends'
                }
            
            # Calculate trend
            avg_first_half = sum(recent_scores[:len(recent_scores)//2]) / (len(recent_scores)//2)
            avg_second_half = sum(recent_scores[len(recent_scores)//2:]) / (len(recent_scores) - len(recent_scores)//2)
            
            change = avg_second_half - avg_first_half
            
            if change > 5:
                trend = 'improving'
                message = "Your performance is trending upward! You're getting stronger!"
            elif change < -5:
                trend = 'declining'
                message = "I notice a slight dip. Don't worry - ups and downs are normal. Need some tips to bounce back?"
            else:
                trend = 'stable'
                message = "You're maintaining consistent performance. Ready to level up?"
            
            return {
                'trend': trend,
                'change': round(change, 1),
                'message': message,
                'average_score': round((avg_first_half + avg_second_half) / 2, 1)
            }
        except Exception as e:
            print(f"Error analyzing progress mood: {e}")
            return {
                'trend': 'error',
                'message': 'Could not analyze trend'
            }