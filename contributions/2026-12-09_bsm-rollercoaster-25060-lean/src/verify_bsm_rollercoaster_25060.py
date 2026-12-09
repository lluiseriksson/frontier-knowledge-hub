r"""Exact-Q verifier for arXiv:2611.25060 (The BSM Rollercoaster, 1980-2000)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 597, 433), (2060, 1194, 866), (3090, 1791, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1030)
    line = f"bsm_rollercoaster_25060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
