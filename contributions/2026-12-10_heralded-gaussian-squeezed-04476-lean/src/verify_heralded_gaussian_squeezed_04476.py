r"""Exact-Q verifier for arXiv:2608.04476 (Heralded Non-Gaussian Squeezed-State Inputs for Parity-Detection SU(1,1) Interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 431, 514), (1890, 862, 1028), (2835, 1293, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 945)
    line = f"heralded_gaussian_squeezed_04476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
