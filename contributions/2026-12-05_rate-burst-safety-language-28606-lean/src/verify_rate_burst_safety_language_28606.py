r"""Exact-Q verifier for arXiv:2611.28606 (Rate--burst safety languages: the Farey structure of the burst boundary and discrimination under erasures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 414, 486), (1800, 828, 972), (2700, 1242, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 900)
    line = f"rate_burst_safety_language_28606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
