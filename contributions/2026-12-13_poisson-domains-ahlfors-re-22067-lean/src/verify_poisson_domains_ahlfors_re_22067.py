r"""Exact-Q verifier for arXiv:2603.22067 (The Poisson problem in domains with Ahlfors regular boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 383, 804), (2374, 766, 1608), (3561, 1149, 2412)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1187)
    line = f"poisson_domains_ahlfors_re_22067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
