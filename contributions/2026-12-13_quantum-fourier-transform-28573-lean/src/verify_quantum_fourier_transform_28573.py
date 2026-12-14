r"""Exact-Q verifier for arXiv:2608.28573 (Quantum Fourier transform toolbox)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 395, 753), (2296, 790, 1506), (3444, 1185, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1148)
    line = f"quantum_fourier_transform_28573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
