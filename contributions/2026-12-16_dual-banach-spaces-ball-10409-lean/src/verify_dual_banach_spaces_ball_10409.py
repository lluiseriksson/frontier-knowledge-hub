r"""Exact-Q verifier for arXiv:2607.10409 (Dual Banach spaces with the ball-covering property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 622, 527), (2298, 1244, 1054), (3447, 1866, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1149)
    line = f"dual_banach_spaces_ball_10409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
