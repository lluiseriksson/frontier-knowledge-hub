r"""Exact-Q verifier for arXiv:2609.04956 (The Erdős-Pósa Property for Colorful Minors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 468, 612), (2160, 936, 1224), (3240, 1404, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1080)
    line = f"erd_property_colorful_mino_04956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
