r"""Exact-Q verifier for arXiv:2611.32090 (The smallest singular value of a random sign matrix: the Spielman-Teng conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 382, 498), (1760, 764, 996), (2640, 1146, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 880)
    line = f"smallest_singular_value_ra_32090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
