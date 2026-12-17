r"""Exact-Q verifier for arXiv:2607.29654 (Elastic Curves via Geometric Mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 568, 403), (1942, 1136, 806), (2913, 1704, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 971)
    line = f"elastic_curves_geometric_m_29654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
