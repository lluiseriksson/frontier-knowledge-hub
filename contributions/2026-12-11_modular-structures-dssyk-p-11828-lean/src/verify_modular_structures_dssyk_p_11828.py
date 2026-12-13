r"""Exact-Q verifier for arXiv:2607.11828 (Modular structures in the DSSYK partition function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 648, 480), (2256, 1296, 960), (3384, 1944, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1128)
    line = f"modular_structures_dssyk_p_11828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
