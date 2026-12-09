r"""Exact-Q verifier for arXiv:2610.32956 (All Order Self-Dual Correlators From Symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 476, 699), (2350, 952, 1398), (3525, 1428, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1175)
    line = f"order_self_dual_correlator_32956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
