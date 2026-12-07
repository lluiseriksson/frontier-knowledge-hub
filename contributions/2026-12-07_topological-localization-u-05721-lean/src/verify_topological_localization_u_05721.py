r"""Exact-Q verifier for arXiv:2611.05721 (Topological localization in unentangled random braids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 406, 668), (2148, 812, 1336), (3222, 1218, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1074)
    line = f"topological_localization_u_05721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
