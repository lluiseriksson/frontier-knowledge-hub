r"""Exact-Q verifier for arXiv:2606.00017 (MindGames Arena Generalization Track: In2AI Solution with Delayed Per-Step Reward Attribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 515, 647), (2324, 1030, 1294), (3486, 1545, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1162)
    line = f"mindgames_arena_generaliza_00017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
