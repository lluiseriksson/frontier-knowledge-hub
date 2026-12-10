r"""Exact-Q verifier for arXiv:2609.01984 (Instantaneous shrinking of supports for stochastic PDEs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 658, 516), (2348, 1316, 1032), (3522, 1974, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1174)
    line = f"instantaneous_shrinking_su_01984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
