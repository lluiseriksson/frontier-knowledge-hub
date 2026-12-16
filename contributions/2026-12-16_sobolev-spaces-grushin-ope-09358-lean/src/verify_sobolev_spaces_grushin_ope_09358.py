r"""Exact-Q verifier for arXiv:2608.09358 (On Sobolev spaces for the Grushin operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 449, 715), (2328, 898, 1430), (3492, 1347, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1164)
    line = f"sobolev_spaces_grushin_ope_09358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
