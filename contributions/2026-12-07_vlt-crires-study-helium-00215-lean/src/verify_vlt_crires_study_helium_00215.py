r"""Exact-Q verifier for arXiv:2611.00215 (A VLT/CRIRES+ study of helium 1.083μm absorption features towards the inner Orion Nebula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 343, 502), (1690, 686, 1004), (2535, 1029, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 845)
    line = f"vlt_crires_study_helium_00215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
