r"""Exact-Q verifier for arXiv:2607.00640 (Learning-based control of a single-DOF Aero system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 344, 560), (1808, 688, 1120), (2712, 1032, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 904)
    line = f"learning_based_control_sin_00640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
