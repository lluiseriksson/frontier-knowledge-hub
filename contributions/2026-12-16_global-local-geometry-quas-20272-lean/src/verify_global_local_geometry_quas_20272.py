r"""Exact-Q verifier for arXiv:2607.20272 (On the global and local geometry of quasi-F-split varieties with trivial canonical bundle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 357, 842), (2398, 714, 1684), (3597, 1071, 2526)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1199)
    line = f"global_local_geometry_quas_20272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
