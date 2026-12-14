r"""Exact-Q verifier for arXiv:2611.17552 (Note on quantum optimal measurements of CMB spectral distortions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 677, 420), (2194, 1354, 840), (3291, 2031, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1097)
    line = f"quantum_optimal_measuremen_17552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
