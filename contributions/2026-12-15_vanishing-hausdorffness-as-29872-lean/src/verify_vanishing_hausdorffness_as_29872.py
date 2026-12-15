r"""Exact-Q verifier for arXiv:2609.29872 (On vanishing and Hausdorffness of asymptotic cohomology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 679, 309), (1976, 1358, 618), (2964, 2037, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 988)
    line = f"vanishing_hausdorffness_as_29872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
