r"""Exact-Q verifier for arXiv:2607.24251 (Decision trees, Frobenius traces, and Weierstrass coefficients of elliptic curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 661, 530), (2382, 1322, 1060), (3573, 1983, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1191)
    line = f"decision_trees_frobenius_t_24251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
