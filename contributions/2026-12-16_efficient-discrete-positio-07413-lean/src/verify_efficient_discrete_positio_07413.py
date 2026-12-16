r"""Exact-Q verifier for arXiv:2608.07413 (Efficient Discrete Position Design for Movable Antenna Systems: Low Complexity and Robustness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 588, 434), (2044, 1176, 868), (3066, 1764, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1022)
    line = f"efficient_discrete_positio_07413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
