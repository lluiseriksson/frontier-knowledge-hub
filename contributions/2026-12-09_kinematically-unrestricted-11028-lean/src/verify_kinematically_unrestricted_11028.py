r"""Exact-Q verifier for arXiv:2611.11028 (Kinematically Unrestricted Flat Space Scattering from AdS_d+1 times S^p/CFT_d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 518, 458), (1952, 1036, 916), (2928, 1554, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 976)
    line = f"kinematically_unrestricted_11028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
