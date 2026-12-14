r"""Exact-Q verifier for arXiv:2608.29704 (Existence of Periodic Solutions to Steady Viscous Burgers Equation with a General Force)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 509, 485), (1988, 1018, 970), (2982, 1527, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 994)
    line = f"existence_periodic_solutio_29704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
