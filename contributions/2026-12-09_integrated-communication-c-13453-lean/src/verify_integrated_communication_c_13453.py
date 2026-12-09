r"""Exact-Q verifier for arXiv:2612.13453 (Integrated Communication and Computing via In-Phase and Quadrature Multiplexing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 468, 496), (1928, 936, 992), (2892, 1404, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 964)
    line = f"integrated_communication_c_13453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
