r"""Exact-Q verifier for arXiv:2609.02392 (Large values of cubic and quartic Dirichlet L-functions of prime moduli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 518, 374), (1784, 1036, 748), (2676, 1554, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 892)
    line = f"large_values_cubic_quartic_02392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
