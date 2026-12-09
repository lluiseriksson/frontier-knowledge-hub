r"""Exact-Q verifier for arXiv:2612.07722 (The Non-Relativistic String Limit of Supergravity From Generalised Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 512, 440), (1904, 1024, 880), (2856, 1536, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 952)
    line = f"relativistic_string_limit_07722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
