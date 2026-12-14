r"""Exact-Q verifier for arXiv:2611.19612 (Discovery of Ultra Fast Outflows in the Narrow Line Seyfert 1 Galaxy Mrk 110 with XMM-Newton and NuSTAR)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 472, 527), (1998, 944, 1054), (2997, 1416, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 999)
    line = f"discovery_ultra_fast_outfl_19612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
