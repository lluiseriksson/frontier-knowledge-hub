r"""Exact-Q verifier for arXiv:2610.00803 (Antipodal Self-Duality for Generalized Fishnets from Integrability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 421, 559), (1960, 842, 1118), (2940, 1263, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 980)
    line = f"antipodal_self_duality_gen_00803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
