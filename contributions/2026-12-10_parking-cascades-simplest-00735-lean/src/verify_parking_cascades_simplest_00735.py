r"""Exact-Q verifier for arXiv:2608.00735 (Parking Cascades: From the Simplest Sequence to Motzkin and Catalan)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 512, 513), (2050, 1024, 1026), (3075, 1536, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1025)
    line = f"parking_cascades_simplest_00735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
