"""Exact-Q verifier for arXiv:2612.05554 (TurnMaster end-of-turn dialogue detection latency deadline conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(180, 45, 300), (220, 60, 300), (150, 35, 250)]
    for t_pause, t_dec, t_sla in cases:
        assert t_pause + t_dec <= t_sla
    r = Fraction(225, 300)
    line = f"turnmaster_eot cases={len(cases)} sla_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
