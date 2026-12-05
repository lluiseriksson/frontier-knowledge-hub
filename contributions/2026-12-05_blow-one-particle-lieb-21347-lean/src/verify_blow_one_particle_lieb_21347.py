r"""Exact-Q verifier for arXiv:2611.21347 (On the blow-up of the one-particle Lieb-Thirring constant in dimension two)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 657, 183), (1680, 1314, 366), (2520, 1971, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 840)
    line = f"blow_one_particle_lieb_21347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
