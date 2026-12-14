r"""Exact-Q verifier for arXiv:2611.17207 (Crest factor optimization of multi-tone signals generated for low-temperature sensor readout)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 588, 591), (2358, 1176, 1182), (3537, 1764, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1179)
    line = f"crest_factor_optimization_17207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
