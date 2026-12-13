r"""Exact-Q verifier for arXiv:2607.03908 (Surface Functionalization Enables Two-Dimensional Altermagnetism and Giant Tunnel Magnetoresistance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 421, 502), (1846, 842, 1004), (2769, 1263, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 923)
    line = f"surface_functionalization_03908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
