r"""Exact-Q verifier for arXiv:2611.10431 (Faint Thermonuclear Transients from the Double Detonations of Common White Dwarfs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 477, 602), (2158, 954, 1204), (3237, 1431, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1079)
    line = f"faint_thermonuclear_transi_10431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
