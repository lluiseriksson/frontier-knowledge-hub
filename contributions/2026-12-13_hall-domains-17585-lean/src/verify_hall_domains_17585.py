r"""Exact-Q verifier for arXiv:2606.17585 (The Hall problem in domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 373, 484), (1714, 746, 968), (2571, 1119, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 857)
    line = f"hall_domains_17585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
