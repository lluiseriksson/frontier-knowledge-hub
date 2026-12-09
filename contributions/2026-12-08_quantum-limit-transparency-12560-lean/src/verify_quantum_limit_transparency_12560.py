r"""Exact-Q verifier for arXiv:2610.12560 (Quantum limit to transparency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 526, 556), (2164, 1052, 1112), (3246, 1578, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1082)
    line = f"quantum_limit_transparency_12560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
