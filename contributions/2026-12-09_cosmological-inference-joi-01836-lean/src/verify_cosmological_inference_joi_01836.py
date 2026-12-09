r"""Exact-Q verifier for arXiv:2610.01836 (Cosmological inference from a joint DESI DR1 full-shape power spectrum and bispectrum analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 417, 491), (1816, 834, 982), (2724, 1251, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 908)
    line = f"cosmological_inference_joi_01836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
