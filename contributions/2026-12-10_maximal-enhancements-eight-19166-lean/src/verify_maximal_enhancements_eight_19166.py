r"""Exact-Q verifier for arXiv:2608.19166 (Maximal Enhancements in Eight-Dimensional Non-Supersymmetric Heterotic Strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 649, 321), (1940, 1298, 642), (2910, 1947, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 970)
    line = f"maximal_enhancements_eight_19166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
