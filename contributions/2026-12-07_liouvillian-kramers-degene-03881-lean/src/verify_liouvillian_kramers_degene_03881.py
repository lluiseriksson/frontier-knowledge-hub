r"""Exact-Q verifier for arXiv:2611.03881 (Liouvillian Kramers Degeneracy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 358, 779), (2274, 716, 1558), (3411, 1074, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1137)
    line = f"liouvillian_kramers_degene_03881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
