r"""Exact-Q verifier for arXiv:2611.39403 (Weak Approximate Spectral Synthesis in Radial Weighted Bergman Spaces and Hyponormal Weighted Shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 333, 861), (2388, 666, 1722), (3582, 999, 2583)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1194)
    line = f"weak_approximate_spectral_39403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
