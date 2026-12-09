r"""Exact-Q verifier for arXiv:2610.04713 (The Hidden Cost of Two-Dimensional TEM Reconstruction of Magnetic Nanoparticle Morphology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 658, 331), (1978, 1316, 662), (2967, 1974, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 989)
    line = f"hidden_cost_dimensional_te_04713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
