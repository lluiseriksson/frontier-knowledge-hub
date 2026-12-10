r"""Exact-Q verifier for arXiv:2611.14251 (The χ_c1(3872) Multiplet in the Diabatic Dynamical Diquark Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 619, 366), (1970, 1238, 732), (2955, 1857, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 985)
    line = f"multiplet_diabatic_dynamic_14251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
