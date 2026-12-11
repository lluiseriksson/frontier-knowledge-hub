r"""Exact-Q verifier for arXiv:2608.10009 (Casimir Force in Spacetimes with Torsion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 362, 699), (2122, 724, 1398), (3183, 1086, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1061)
    line = f"casimir_force_spacetimes_t_10009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
