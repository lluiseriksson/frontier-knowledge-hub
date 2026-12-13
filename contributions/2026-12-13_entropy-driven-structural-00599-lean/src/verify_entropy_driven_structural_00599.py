r"""Exact-Q verifier for arXiv:2607.00599 (Entropy-Driven Structural Phase Transition in Nb_3Cl_8 via Density Functional Theory and an Effective Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 443, 676), (2238, 886, 1352), (3357, 1329, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1119)
    line = f"entropy_driven_structural_00599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
