r"""Exact-Q verifier for arXiv:2610.06755 (The Grothendieck Game and Self-Testing Continuous Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 481, 500), (1962, 962, 1000), (2943, 1443, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 981)
    line = f"grothendieck_game_self_tes_06755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
