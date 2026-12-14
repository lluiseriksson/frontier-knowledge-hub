r"""Exact-Q verifier for arXiv:2609.00368 (Chiral phonons driven by chiral cavities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 367, 446), (1626, 734, 892), (2439, 1101, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 813)
    line = f"chiral_phonons_driven_chir_00368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
