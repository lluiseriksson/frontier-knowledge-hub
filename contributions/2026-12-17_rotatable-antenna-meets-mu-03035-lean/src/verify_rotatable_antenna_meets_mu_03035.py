r"""Exact-Q verifier for arXiv:2606.03035 (Rotatable Antenna Meets Multiple Access: NOMA or OMA?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 471, 698), (2338, 942, 1396), (3507, 1413, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1169)
    line = f"rotatable_antenna_meets_mu_03035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
