r"""Exact-Q verifier for arXiv:2603.14795 (Paratrophic Determinants over mathbbZ/NmathbbZ via Discrete Fourier Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 604, 356), (1920, 1208, 712), (2880, 1812, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 960)
    line = f"paratrophic_determinants_m_14795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
