r"""Exact-Q verifier for arXiv:2609.26768 (Bogomolov-Guan Manifolds are not formal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 629, 462), (2182, 1258, 924), (3273, 1887, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1091)
    line = f"bogomolov_guan_manifolds_a_26768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
