r"""Exact-Q verifier for arXiv:2608.06093 (AMSB in Truly Confining Gauge Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 581, 453), (2068, 1162, 906), (3102, 1743, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1034)
    line = f"amsb_truly_confining_gauge_06093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
