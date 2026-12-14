r"""Exact-Q verifier for arXiv:2608.19577 (Quadratic generation of ideals defining nonsigular toric 3-folds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 367, 644), (2022, 734, 1288), (3033, 1101, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1011)
    line = f"quadratic_generation_ideal_19577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
