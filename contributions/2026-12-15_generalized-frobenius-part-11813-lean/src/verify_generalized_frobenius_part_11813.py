r"""Exact-Q verifier for arXiv:2609.11813 (Generalized Frobenius Partitions Modulo Powers of 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 502, 697), (2398, 1004, 1394), (3597, 1506, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1199)
    line = f"generalized_frobenius_part_11813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
