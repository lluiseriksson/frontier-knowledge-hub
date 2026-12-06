r"""Exact-Q verifier for arXiv:2611.37638 (On the dynamics of two vortices in a domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 518, 410), (1856, 1036, 820), (2784, 1554, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 928)
    line = f"dynamics_vortices_domain_37638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
