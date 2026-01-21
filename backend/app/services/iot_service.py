import random
from datetime import datetime

class IoTSimulatorService:
    """Simulates IoT equipment data"""
    
    def get_mock_equipment_data(self):
        return {
            'treadmill_1': {
                'status': 'active',
                'speed': random.uniform(5.0, 12.0),
                'incline': random.randint(0, 15),
                'distance': random.uniform(0, 5.0),
                'calories': random.randint(50, 300)
            },
            'bike_1': {
                'status': 'idle',
                'resistance': random.randint(1, 10),
                'rpm': 0,
                'distance': 0
            }
        }
    
    def simulate_heartrate(self, user_id: int):
        base_hr = 70
        exercise_increase = random.randint(30, 80)
        
        return {
            'user_id': user_id,
            'heartrate': base_hr + exercise_increase,
            'timestamp': datetime.utcnow().isoformat(),
            'zone': self._get_hr_zone(base_hr + exercise_increase)
        }
    
    def _get_hr_zone(self, hr):
        if hr < 100:
            return 'rest'
        elif hr < 120:
            return 'warmup'
        elif hr < 140:
            return 'fat_burn'
        elif hr < 160:
            return 'cardio'
        else:
            return 'peak'
    
    def adjust_resistance(self, equipment_id: str, resistance: int):
        return {
            'equipment_id': equipment_id,
            'resistance': resistance,
            'status': 'adjusted',
            'timestamp': datetime.utcnow().isoformat()
        }