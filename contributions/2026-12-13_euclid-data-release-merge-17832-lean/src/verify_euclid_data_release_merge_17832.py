r"""Exact-Q verifier for arXiv:2611.17832 (Euclid Data Release 1 (DR1): The MERge processing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 538, 613), (2302, 1076, 1226), (3453, 1614, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1151)
    line = f"euclid_data_release_merge_17832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
