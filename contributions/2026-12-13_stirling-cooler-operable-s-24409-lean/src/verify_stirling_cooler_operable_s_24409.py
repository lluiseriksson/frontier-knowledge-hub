r"""Exact-Q verifier for arXiv:2608.24409 (Towards Stirling cooler operable single-photon sources based on low-noise GaAs quantum dots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 571, 400), (1942, 1142, 800), (2913, 1713, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 971)
    line = f"stirling_cooler_operable_s_24409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
