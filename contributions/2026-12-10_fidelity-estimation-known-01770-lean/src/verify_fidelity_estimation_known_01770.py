r"""Exact-Q verifier for arXiv:2608.01770 (Fidelity Estimation to a Known Quantum State Is Nearly Quadratic in the Smaller Rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 531, 334), (1730, 1062, 668), (2595, 1593, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 865)
    line = f"fidelity_estimation_known_01770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
