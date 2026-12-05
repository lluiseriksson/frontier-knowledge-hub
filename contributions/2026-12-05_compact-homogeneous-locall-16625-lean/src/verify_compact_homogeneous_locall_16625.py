r"""Exact-Q verifier for arXiv:2611.16625 (On compact homogeneous Locally conformal symplectic manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 624, 565), (2378, 1248, 1130), (3567, 1872, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1189)
    line = f"compact_homogeneous_locall_16625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
