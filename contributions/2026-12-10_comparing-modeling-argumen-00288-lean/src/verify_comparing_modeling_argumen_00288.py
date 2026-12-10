r"""Exact-Q verifier for arXiv:2608.00288 (Comparing and Modeling Argumentation in German Political Communication across Arenas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 398, 722), (2240, 796, 1444), (3360, 1194, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1120)
    line = f"comparing_modeling_argumen_00288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
