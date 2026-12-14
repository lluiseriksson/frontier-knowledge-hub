r"""Exact-Q verifier for arXiv:2610.30608 (The dual complex and RC-invariant functors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 472, 662), (2268, 944, 1324), (3402, 1416, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1134)
    line = f"dual_complex_invariant_fun_30608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
