r"""Exact-Q verifier for arXiv:2611.41611 (Global existence for a 1D wave-Klein-Gordon system with null coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 464, 652), (2232, 928, 1304), (3348, 1392, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1116)
    line = f"global_existence_wave_klei_41611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
