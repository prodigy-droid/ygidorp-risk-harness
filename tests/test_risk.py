import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "src"))
from risk import position_size, r_multiple, drawdown_floor
from indicators import atr, swing_highs

def test_position_size():
    # 1% of 10,000 = 100 risk; 50-pip stop on 100k contract -> 0.2 lots
    assert abs(position_size(10_000, 0.01, 1.1000, 1.0950) - 0.2) < 1e-9

def test_r_multiple():
    assert r_multiple(100, 99, 105) == 5.0

def test_drawdown_floor():
    assert drawdown_floor(1_500_000, 0.06) == 1_410_000

def test_atr_and_swings():
    highs = [10, 11, 12, 11, 10, 11, 13, 12, 11, 10, 11, 12, 11, 10, 11, 12]
    lows = [h - 1 for h in highs]
    closes = [h - 0.5 for h in highs]
    assert atr(highs, lows, closes) > 0
    assert 6 in swing_highs(highs, sensitivity=2)
