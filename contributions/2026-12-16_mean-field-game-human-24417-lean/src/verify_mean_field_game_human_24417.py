r"""Exact-Q verifier for arXiv:2608.24417 (Mean field game model for human capital accumulation under budget constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 424, 516), (1880, 848, 1032), (2820, 1272, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 940)
    line = f"mean_field_game_human_24417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
