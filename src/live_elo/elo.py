import math
from typing import Tuple

def calculate_elo(rating1: int, rating2: int, score1: int, score2: int, k_factor: int = 32) -> Tuple[int, int]:
    """Calculate new ELO ratings for both players."""
    total_score = score1 + score2
    if total_score == 0:
        return rating1, rating2
        
    multiplier = 4/math.pi * math.atan(total_score)
    
    actual_score1 = score1 / total_score
    actual_score2 = score2 / total_score
    
    # Calculate expected scores
    expected_score1 = 1 / (1 + 10 ** ((rating2 - rating1) / 400))
    expected_score2 = 1 / (1 + 10 ** ((rating1 - rating2) / 400))
    
    # Calculate new ratings
    new_rating1 = round(rating1 + k_factor * (actual_score1 - expected_score1) * multiplier)
    new_rating2 = round(rating2 + k_factor * (actual_score2 - expected_score2) * multiplier)
    
    return int(new_rating1), int(new_rating2)
