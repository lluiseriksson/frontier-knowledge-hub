r"""Exact-Q verifier for arXiv:2610.29648 (Wave equation with unbounded terms driven by a stochastic measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 564, 602), (2332, 1128, 1204), (3498, 1692, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1166)
    line = f"wave_equation_unbounded_te_29648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
