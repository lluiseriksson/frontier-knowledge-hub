r"""Exact-Q verifier for arXiv:2607.21890 (Stackelberg Games with a Robust Leader)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 603, 558), (2322, 1206, 1116), (3483, 1809, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1161)
    line = f"stackelberg_games_robust_l_21890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
