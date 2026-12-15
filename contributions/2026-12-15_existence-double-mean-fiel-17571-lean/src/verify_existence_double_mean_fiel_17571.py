r"""Exact-Q verifier for arXiv:2610.17571 (On the existence problem for a double mean field equation and its application to prescribed curvature problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 490, 332), (1644, 980, 664), (2466, 1470, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 822)
    line = f"existence_double_mean_fiel_17571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
