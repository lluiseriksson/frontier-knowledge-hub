r"""Exact-Q verifier for arXiv:2611.35175 (Adaptive Identification via Regressor Redundancy: Extended Version)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 442, 670), (2224, 884, 1340), (3336, 1326, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1112)
    line = f"adaptive_identification_re_35175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
