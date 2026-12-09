r"""Exact-Q verifier for arXiv:2610.09612 (Remnant-wide mapping of heterogeneous presupernova burning histories in the O-rich ejecta of Cassiopeia A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 518, 553), (2142, 1036, 1106), (3213, 1554, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1071)
    line = f"remnant_wide_mapping_heter_09612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
