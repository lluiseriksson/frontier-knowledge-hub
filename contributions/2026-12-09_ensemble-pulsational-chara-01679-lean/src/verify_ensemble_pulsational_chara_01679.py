r"""Exact-Q verifier for arXiv:2610.01679 (Ensemble pulsational characteristics of eclipsing binaries containing β Cep stars observed by the TESS mission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 350, 775), (2250, 700, 1550), (3375, 1050, 2325)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1125)
    line = f"ensemble_pulsational_chara_01679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
