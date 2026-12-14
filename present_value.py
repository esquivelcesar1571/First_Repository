import math


def present_value_discrete(cash_flows: list[float], rate: float) -> float:
    """Calculate present value for cash flows at t = 1, 2, ..., n."""
    if rate <= -1:
        raise ValueError("Discount rate must be greater than -1.")
    return sum(cf / ((1 + rate) ** t) for t, cf in enumerate(cash_flows, start=1))


def present_value_continuous(cash_flows: list[float], delta: float) -> float:
    """Calculate present value under continuous compounding at force of interest delta."""
    return sum(cf * math.exp(-delta * t) for t, cf in enumerate(cash_flows, start=1))


def rate_sensitivity(cash_flows: list[float], rate: float, bump: float = 0.0001) -> float:
    """Approximate d(PV)/dr using a small central rate bump."""
    pv_up = present_value_discrete(cash_flows, rate + bump)
    pv_down = present_value_discrete(cash_flows, rate - bump)
    return (pv_up - pv_down) / (2 * bump)


if __name__ == "__main__":
    # Example: $1,000 paid each year for 5 years at a 5% annual rate
    flows = [1000.0] * 5
    r = 0.05

    pv = present_value_discrete(flows, r)
    pv_cont = present_value_continuous(flows, math.log(1 + r))
    dpv_dr = rate_sensitivity(flows, r)

    print(f"Discrete PV (r={r:.2%}):   ${pv:,.2f}")
    print(f"Continuous PV:             ${pv_cont:,.2f}")
    print(f"Approx d(PV)/dr:           ${dpv_dr:,.2f} per 1.00 (or ${dpv_dr * 0.01:,.2f} per +1% rate)")
	    # Practice catching a ValueError with an invalid rate (-1.5)
    try:
        bad_pv = present_value_discrete(flows, -1.5)
        print(f"Bad PV: ${bad_pv:,.2f}")
    except ValueError as e:
        print(f"Caught expected error: {e}")
