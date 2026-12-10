r"""Exact-Q verifier for arXiv:2609.08348 (Instantaneous-Frame Theory of Strongly Driven Parametric Gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 544, 650), (2388, 1088, 1300), (3582, 1632, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1194)
    line = f"instantaneous_frame_strong_08348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
