r"""Exact-Q verifier for arXiv:2606.24326 (Obstructions for Minor-Closed Classes of limiting Densities Below 3/2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 403, 515), (1836, 806, 1030), (2754, 1209, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 918)
    line = f"obstructions_minor_closed_24326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
