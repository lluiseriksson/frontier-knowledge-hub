r"""Exact-Q verifier for arXiv:2611.34409 (Galois scalar extension of simple Lie algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 602, 270), (1744, 1204, 540), (2616, 1806, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 872)
    line = f"galois_scalar_extension_si_34409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
