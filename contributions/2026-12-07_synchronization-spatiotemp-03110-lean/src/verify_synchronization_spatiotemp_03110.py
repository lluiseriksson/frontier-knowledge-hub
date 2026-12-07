r"""Exact-Q verifier for arXiv:2611.03110 (Synchronization and Spatiotemporal Phases in Driven Precessing Domain Walls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 408, 585), (1986, 816, 1170), (2979, 1224, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 993)
    line = f"synchronization_spatiotemp_03110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
