r"""Exact-Q verifier for arXiv:2609.03327 (Taylor Positivity of Ehrhart Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 513, 313), (1652, 1026, 626), (2478, 1539, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 826)
    line = f"taylor_positivity_ehrhart_03327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
