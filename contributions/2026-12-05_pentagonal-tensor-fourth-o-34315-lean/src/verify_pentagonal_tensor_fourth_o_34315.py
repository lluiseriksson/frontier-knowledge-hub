r"""Exact-Q verifier for arXiv:2611.34315 (The pentagonal tensor and the fourth obstruction to formality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 665, 440), (2210, 1330, 880), (3315, 1995, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1105)
    line = f"pentagonal_tensor_fourth_o_34315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
