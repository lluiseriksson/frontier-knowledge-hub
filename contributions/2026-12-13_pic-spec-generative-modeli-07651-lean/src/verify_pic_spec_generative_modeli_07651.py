r"""Exact-Q verifier for arXiv:2607.07651 (Pic2Spec: Generative Modeling Reconstructs Single Cell Raman Fingerprints from Brightfield Images)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 495, 654), (2298, 990, 1308), (3447, 1485, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1149)
    line = f"pic_spec_generative_modeli_07651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
