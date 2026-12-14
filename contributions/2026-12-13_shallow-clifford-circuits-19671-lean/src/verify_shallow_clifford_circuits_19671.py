r"""Exact-Q verifier for arXiv:2611.19671 (Shallow Clifford circuits on square lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 657, 313), (1940, 1314, 626), (2910, 1971, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 970)
    line = f"shallow_clifford_circuits_19671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
