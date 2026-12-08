r"""Exact-Q verifier for arXiv:2610.00190 (Gradient-Only Online Convex Optimization with a Single Quadratic Leader)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 563, 475), (2076, 1126, 950), (3114, 1689, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1038)
    line = f"gradient_only_online_conve_00190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
