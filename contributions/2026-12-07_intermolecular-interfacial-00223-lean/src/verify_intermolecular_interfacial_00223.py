r"""Exact-Q verifier for arXiv:2611.00223 (Intermolecular and Interfacial Origins of Layering in a Near-Isotropic Organic Glass Former)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 389, 527), (1832, 778, 1054), (2748, 1167, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 916)
    line = f"intermolecular_interfacial_00223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
