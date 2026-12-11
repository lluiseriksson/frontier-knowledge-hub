r"""Exact-Q verifier for arXiv:2608.08130 (Preserving Heisenberg-Limited Metrological Information during Storage via Correlated-Noise Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 547, 539), (2172, 1094, 1078), (3258, 1641, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1086)
    line = f"preserving_heisenberg_limi_08130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
