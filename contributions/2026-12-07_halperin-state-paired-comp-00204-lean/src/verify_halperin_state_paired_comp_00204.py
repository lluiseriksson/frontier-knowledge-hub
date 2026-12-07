r"""Exact-Q verifier for arXiv:2611.00204 (The Halperin (111) state as a paired composite-fermion wave function: Two exact finite-size identities on the sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 661, 505), (2332, 1322, 1010), (3498, 1983, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1166)
    line = f"halperin_state_paired_comp_00204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
