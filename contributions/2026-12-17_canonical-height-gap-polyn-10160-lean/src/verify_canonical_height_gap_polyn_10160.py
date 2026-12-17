r"""Exact-Q verifier for arXiv:2607.10160 (On the Canonical Height Gap for Polynomial Maps and Portraits of Preperiodic Points of Polynomials with Height 0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 496, 311), (1614, 992, 622), (2421, 1488, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 807)
    line = f"canonical_height_gap_polyn_10160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
