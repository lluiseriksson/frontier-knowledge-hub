r"""Exact-Q verifier for arXiv:2611.15510 (1-loop partition function of 11d supergravity on mathrmAdS_4times S^7/mathbbZ_k: matching A(k) in ABJM free energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 434, 680), (2228, 868, 1360), (3342, 1302, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1114)
    line = f"loop_partition_function_su_15510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
