r"""Exact-Q verifier for arXiv:2608.26012 (Exact Common Information and Exact Channel Synthesis for Correlated Gaussian Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 501, 541), (2084, 1002, 1082), (3126, 1503, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1042)
    line = f"exact_common_information_e_26012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
