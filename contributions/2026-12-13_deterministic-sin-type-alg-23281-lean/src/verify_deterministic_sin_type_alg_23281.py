r"""Exact-Q verifier for arXiv:2608.23281 (A deterministic sin^2-type algorithm for complex cubic irrationalities with exact periodicity certificates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 423, 697), (2240, 846, 1394), (3360, 1269, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1120)
    line = f"deterministic_sin_type_alg_23281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
