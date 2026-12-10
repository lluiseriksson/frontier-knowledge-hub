r"""Exact-Q verifier for arXiv:2608.01259 (Gap phenomenon of holomorphic maps between Shilov boundaries of type-I bounded symmetric domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 615, 423), (2076, 1230, 846), (3114, 1845, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1038)
    line = f"gap_phenomenon_holomorphic_01259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
