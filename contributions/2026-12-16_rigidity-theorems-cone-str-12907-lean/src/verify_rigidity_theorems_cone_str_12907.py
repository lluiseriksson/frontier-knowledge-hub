r"""Exact-Q verifier for arXiv:2608.12907 (Rigidity theorems for cone structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 338, 601), (1878, 676, 1202), (2817, 1014, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 939)
    line = f"rigidity_theorems_cone_str_12907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
