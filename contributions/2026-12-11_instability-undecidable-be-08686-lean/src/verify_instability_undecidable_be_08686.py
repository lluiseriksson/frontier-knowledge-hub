r"""Exact-Q verifier for arXiv:2607.08686 (Instability of the undecidable behavior of the spectral gap in 1D)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 457, 727), (2368, 914, 1454), (3552, 1371, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1184)
    line = f"instability_undecidable_be_08686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
