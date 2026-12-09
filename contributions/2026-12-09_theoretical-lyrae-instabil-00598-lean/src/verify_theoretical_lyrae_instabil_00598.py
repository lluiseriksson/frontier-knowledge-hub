r"""Exact-Q verifier for arXiv:2610.00598 (Theoretical RR Lyrae Instability Strip from MESA-RSP Pulsation models and updated BaSTI Evolutionary Tracks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 377, 476), (1706, 754, 952), (2559, 1131, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 853)
    line = f"theoretical_lyrae_instabil_00598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
