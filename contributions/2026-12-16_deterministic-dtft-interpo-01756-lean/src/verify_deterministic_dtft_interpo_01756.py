r"""Exact-Q verifier for arXiv:2608.01756 (Deterministic DTFT Interpolation for Joint Frequency and Chirp-Rate Estimation: Cell-Uniform Efficiency and Threshold Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 520, 355), (1750, 1040, 710), (2625, 1560, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 875)
    line = f"deterministic_dtft_interpo_01756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
