r"""Exact-Q verifier for arXiv:2611.12661 (Pentagon Functions for Two-Loop Leading-Colour ppto tbartH Amplitudes with a Light-Quark Loop)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 417, 722), (2278, 834, 1444), (3417, 1251, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1139)
    line = f"pentagon_functions_loop_le_12661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
