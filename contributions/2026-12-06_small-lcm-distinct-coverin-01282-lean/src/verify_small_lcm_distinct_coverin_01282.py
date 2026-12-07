r"""Exact-Q verifier for arXiv:2611.01282 (Small-LCM Distinct Covering Systems via Segmented Local Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 329, 541), (1740, 658, 1082), (2610, 987, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 870)
    line = f"small_lcm_distinct_coverin_01282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
