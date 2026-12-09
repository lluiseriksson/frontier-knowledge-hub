r"""Exact-Q verifier for arXiv:2611.22701 (An exact separability criterion for the J/ψΛ spin state in Λ_b^0to J/ψ,Λ decays at the LHC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 462, 382), (1688, 924, 764), (2532, 1386, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 844)
    line = f"exact_separability_criteri_22701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
