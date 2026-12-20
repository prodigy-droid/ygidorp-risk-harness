"""Textbook indicator primitives (generic, parameterised by caller)."""

def atr(highs, lows, closes, period=14):
    if len(closes) < period + 1:
        raise ValueError("not enough bars")
    trs = []
    for i in range(1, len(closes)):
        trs.append(max(highs[i] - lows[i],
                       abs(highs[i] - closes[i - 1]),
                       abs(lows[i] - closes[i - 1])))
    return sum(trs[-period:]) / period

def swing_highs(highs, sensitivity=3):
    out = []
    for i in range(sensitivity, len(highs) - sensitivity):
        window = highs[i - sensitivity:i + sensitivity + 1]
        if highs[i] == max(window):
            out.append(i)
    return out
