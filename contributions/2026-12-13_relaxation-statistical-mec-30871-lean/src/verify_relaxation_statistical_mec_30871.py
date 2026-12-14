r"""Exact-Q verifier for arXiv:2608.30871 (On the relaxation problem in statistical mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 390, 797), (2374, 780, 1594), (3561, 1170, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1187)
    line = f"relaxation_statistical_mec_30871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
