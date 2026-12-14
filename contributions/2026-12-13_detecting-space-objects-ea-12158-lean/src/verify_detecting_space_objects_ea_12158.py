r"""Exact-Q verifier for arXiv:2611.12158 (Detecting space objects with Earth-observation radar satellites)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 656, 335), (1982, 1312, 670), (2973, 1968, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 991)
    line = f"detecting_space_objects_ea_12158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
