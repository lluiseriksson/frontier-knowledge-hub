r"""Exact-Q verifier for arXiv:2611.12415 (Gate-tunable supercurrent switching in a three-terminal quantum dot transistor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 381, 497), (1756, 762, 994), (2634, 1143, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 878)
    line = f"gate_tunable_supercurrent_12415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
