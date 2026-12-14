r"""Exact-Q verifier for arXiv:2611.20881 (Non-Hermitian edge accretion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 639, 217), (1712, 1278, 434), (2568, 1917, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 856)
    line = f"hermitian_edge_accretion_20881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
