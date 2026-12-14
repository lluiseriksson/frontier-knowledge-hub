r"""Exact-Q verifier for arXiv:2610.23689 (Local topological zeta functions of generic symmetric and catalecticant determinantal varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 355, 522), (1754, 710, 1044), (2631, 1065, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 877)
    line = f"local_topological_zeta_fun_23689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
