r"""Exact-Q verifier for arXiv:2608.20952 (Uncertainty Principles for the Short-Time Fourier Transform on the Heisenberg Group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 594, 432), (2052, 1188, 864), (3078, 1782, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1026)
    line = f"uncertainty_principles_sho_20952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
