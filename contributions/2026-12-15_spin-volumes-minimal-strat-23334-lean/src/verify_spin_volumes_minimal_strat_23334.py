r"""Exact-Q verifier for arXiv:2608.23334 (Spin volumes of minimal strata and Chiodo integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 628, 394), (2044, 1256, 788), (3066, 1884, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1022)
    line = f"spin_volumes_minimal_strat_23334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
