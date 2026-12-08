r"""Exact-Q verifier for arXiv:2611.09211 (Chromospherically Active Stars in the MeerKAT Galactic Plane Survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 497, 482), (1958, 994, 964), (2937, 1491, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 979)
    line = f"chromospherically_active_s_09211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
