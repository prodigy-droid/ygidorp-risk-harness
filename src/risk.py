"""Generic risk calculations. No strategy logic, no order placement."""

def position_size(equity: float, risk_fraction: float, entry: float,
                  stop: float, contract_size: float = 100_000) -> float:
    """Lots such that hitting `stop` loses equity * risk_fraction."""
    distance = abs(entry - stop)
    if distance == 0 or equity <= 0 or risk_fraction <= 0:
        raise ValueError("invalid inputs")
    return (equity * risk_fraction) / (distance * contract_size)

def r_multiple(entry: float, stop: float, target: float) -> float:
    risk = abs(entry - stop)
    if risk == 0:
        raise ValueError("zero risk distance")
    return abs(target - entry) / risk

def drawdown_floor(start_equity: float, max_loss_fraction: float) -> float:
    """Static floor: equity level that must not be breached."""
    return start_equity * (1 - max_loss_fraction)
