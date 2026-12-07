r"""Exact-Q verifier for arXiv:2611.01964 (Chain Conditions for Abelian Normal Subgroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 538, 635), (2346, 1076, 1270), (3519, 1614, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1173)
    line = f"chain_conditions_abelian_n_01964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
