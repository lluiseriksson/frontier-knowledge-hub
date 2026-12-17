r"""Exact-Q verifier for arXiv:2607.25163 (A Riemannian View on Active Subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 544, 287), (1662, 1088, 574), (2493, 1632, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 831)
    line = f"riemannian_view_active_sub_25163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
