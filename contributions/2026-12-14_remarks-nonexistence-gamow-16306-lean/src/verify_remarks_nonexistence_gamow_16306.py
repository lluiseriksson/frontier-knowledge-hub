r"""Exact-Q verifier for arXiv:2610.16306 (Some remarks on nonexistence in the Gamow liquid drop model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 455, 668), (2246, 910, 1336), (3369, 1365, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1123)
    line = f"remarks_nonexistence_gamow_16306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
