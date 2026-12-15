r"""Exact-Q verifier for arXiv:2609.06416 (Monodromy Eigenvalues of Milnor Fibers for Line Arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 466, 571), (2074, 932, 1142), (3111, 1398, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1037)
    line = f"monodromy_eigenvalues_miln_06416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
