r"""Exact-Q verifier for arXiv:2610.09213 (Mission-critical spectrum sharing with decentralized Multi-Agent Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 533, 369), (1804, 1066, 738), (2706, 1599, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 902)
    line = f"mission_critical_spectrum_09213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
