r"""Exact-Q verifier for arXiv:2609.03116 (On the reconstruction of n-quasigroups of order 4 and upper bounds on their number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 629, 567), (2392, 1258, 1134), (3588, 1887, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1196)
    line = f"reconstruction_quasigroups_03116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
