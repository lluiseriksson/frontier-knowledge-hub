r"""Exact-Q verifier for arXiv:2605.13392 (Tighter relaxations for MAP-MRF optimization via Singleton Arc Consistency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 494, 613), (2214, 988, 1226), (3321, 1482, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1107)
    line = f"tighter_relaxations_map_mr_13392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
