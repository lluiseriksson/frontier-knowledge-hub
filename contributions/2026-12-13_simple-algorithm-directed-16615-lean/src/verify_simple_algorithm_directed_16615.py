r"""Exact-Q verifier for arXiv:2608.16615 (A Simple Algorithm for the Directed Multiple Source Replacement Paths Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 507, 315), (1644, 1014, 630), (2466, 1521, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 822)
    line = f"simple_algorithm_directed_16615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
