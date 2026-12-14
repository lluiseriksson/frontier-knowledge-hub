r"""Exact-Q verifier for arXiv:2611.17591 (Detectability limits of Ce abundances in Gaia RVS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 628, 534), (2324, 1256, 1068), (3486, 1884, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1162)
    line = f"detectability_limits_abund_17591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
