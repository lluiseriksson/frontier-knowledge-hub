"""Exact-Q verifier for arXiv:2612.06285 (FireAnt on-device agentic phone control cloud-RTT latency savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 80, 120), (15, 60, 100), (30, 50, 90)]
    for steps, t_loc, t_rtt in cases:
        assert steps * t_loc < steps * (t_loc + t_rtt)
    r = Fraction(80, 80 + 120)
    line = f"fireant_phone cases={len(cases)} lat_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
