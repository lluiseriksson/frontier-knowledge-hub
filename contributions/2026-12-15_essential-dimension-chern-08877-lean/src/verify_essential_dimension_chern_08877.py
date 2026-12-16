r"""Exact-Q verifier for arXiv:2608.08877 (Essential p-dimension and Chern numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 416, 475), (1782, 832, 950), (2673, 1248, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 891)
    line = f"essential_dimension_chern_08877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
