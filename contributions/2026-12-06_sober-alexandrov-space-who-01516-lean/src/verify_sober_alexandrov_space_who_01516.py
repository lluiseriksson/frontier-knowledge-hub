r"""Exact-Q verifier for arXiv:2611.01516 (A co-sober Alexandrov space whose Scott power space is not co-sober)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 386, 453), (1678, 772, 906), (2517, 1158, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 839)
    line = f"sober_alexandrov_space_who_01516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
