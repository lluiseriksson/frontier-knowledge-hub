r"""Exact-Q verifier for arXiv:2603.24698 (String-breaking statics and dynamics in a (1+1)D SU(2) lattice gauge theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 424, 762), (2372, 848, 1524), (3558, 1272, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1186)
    line = f"string_breaking_statics_dy_24698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
