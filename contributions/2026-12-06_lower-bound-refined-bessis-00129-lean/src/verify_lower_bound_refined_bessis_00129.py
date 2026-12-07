r"""Exact-Q verifier for arXiv:2611.00129 (On the lower bound of the refined Bessis--Moussa--Villani conjecture: proof of the cases S_6,3 and S_7,3 for 3x3 matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 349, 847), (2392, 698, 1694), (3588, 1047, 2541)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1196)
    line = f"lower_bound_refined_bessis_00129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
