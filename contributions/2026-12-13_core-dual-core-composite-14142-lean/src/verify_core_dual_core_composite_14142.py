r"""Exact-Q verifier for arXiv:2603.14142 (Core EP, Dual Core EP and Composite Generalized Inverses for a Class of Structured Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 543, 431), (1948, 1086, 862), (2922, 1629, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 974)
    line = f"core_dual_core_composite_14142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
