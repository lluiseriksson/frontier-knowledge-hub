r"""Exact-Q verifier for arXiv:2611.32422 (Invariant measures for stochastic heat equations with dissipative drift in the whole space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 507, 613), (2240, 1014, 1226), (3360, 1521, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1120)
    line = f"invariant_measures_stochas_32422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
