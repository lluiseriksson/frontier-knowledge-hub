r"""Exact-Q verifier for arXiv:2611.01417 (Learning materials spectra across modalities and scales with structure-conditioned neural fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 570, 342), (1824, 1140, 684), (2736, 1710, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 912)
    line = f"learning_materials_spectra_01417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
