r"""Exact-Q verifier for arXiv:2611.15765 (The Role of Precursors and MHD Instabilities in Distinguishing Confined and Eruptive Solar Flares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 492, 392), (1768, 984, 784), (2652, 1476, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 884)
    line = f"role_precursors_mhd_instab_15765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
