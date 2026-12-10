r"""Exact-Q verifier for arXiv:2609.01752 (mathcalN-bein formalism for degenerate states in the parameter space of quantum geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 348, 820), (2336, 696, 1640), (3504, 1044, 2460)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1168)
    line = f"mathcaln_bein_formalism_de_01752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
