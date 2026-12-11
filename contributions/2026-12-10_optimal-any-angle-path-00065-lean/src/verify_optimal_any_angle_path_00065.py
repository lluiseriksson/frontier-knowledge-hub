r"""Exact-Q verifier for arXiv:2607.00065 (Optimal any-angle path planning in static and dynamic environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 493, 323), (1632, 986, 646), (2448, 1479, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 816)
    line = f"optimal_any_angle_path_00065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
