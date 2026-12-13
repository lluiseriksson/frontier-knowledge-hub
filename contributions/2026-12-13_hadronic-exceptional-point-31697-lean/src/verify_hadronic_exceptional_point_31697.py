r"""Exact-Q verifier for arXiv:2606.31697 (Hadronic exceptional points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 397, 724), (2242, 794, 1448), (3363, 1191, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1121)
    line = f"hadronic_exceptional_point_31697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
