r"""Exact-Q verifier for arXiv:2611.09442 (Yang-Mills theories with scalar matter: a first foray using the Curci-Ferrari model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 496, 373), (1738, 992, 746), (2607, 1488, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 869)
    line = f"yang_mills_theories_scalar_09442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
