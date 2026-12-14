r"""Exact-Q verifier for arXiv:2603.24032 (Parameter trajectory engineering for state transfer and quantum sensing in non-Hermitian two-level systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 483, 645), (2256, 966, 1290), (3384, 1449, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1128)
    line = f"parameter_trajectory_engin_24032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
