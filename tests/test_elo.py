from live_elo.elo import calculate_elo

def test_calculate_elo_equal_ratings_win():
    r1, r2 = 1500, 1500
    n1, n2 = calculate_elo(r1, r2, 3, 0)
    assert n1 > 1500
    assert n2 < 1500

def test_calculate_elo_equal_ratings_draw():
    # In this system, scores are games (e.g. 2-2). 
    # But usually TT matches don't end in draws unless unfinished.
    # Assuming 2-2 is valid input for calculation logic.
    r1, r2 = 1500, 1500
    n1, n2 = calculate_elo(r1, r2, 2, 2)
    # Total score 4. arctan(4) * 4/pi > 1. 
    # actual 0.5, expected 0.5. diff 0. 
    # So ratings should stay same.
    assert n1 == 1500
    assert n2 == 1500

def test_calculate_elo_stronger_wins():
    r1, r2 = 2000, 1000
    n1, n2 = calculate_elo(r1, r2, 3, 0)
    # Stronger player wins, should gain very little
    assert n1 >= 2000
    assert n1 - 2000 < 50  # Should be small gain

def test_calculate_elo_weaker_wins():
    r1, r2 = 2000, 1000
    n1, n2 = calculate_elo(r1, r2, 0, 3)
    # Weaker player wins, should gain a lot
    assert n2 > 1000 + 10 # significant gain
    assert n1 < 2000 - 10

def test_zero_score():
    r1, r2 = 1500, 1500
    n1, n2 = calculate_elo(r1, r2, 0, 0)
    assert n1 == 1500
    assert n2 == 1500
