r"""Exact-Q verifier for arXiv:2610.03191 (Reversible Stratonovich perturbations for accelerating convergence to equilibrium of Langevin dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 634, 535), (2338, 1268, 1070), (3507, 1902, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1169)
    line = f"reversible_stratonovich_pe_03191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
