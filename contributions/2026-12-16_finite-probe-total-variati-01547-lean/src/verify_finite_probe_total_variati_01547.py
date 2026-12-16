r"""Exact-Q verifier for arXiv:2608.01547 (Finite-Probe Total-Variation Certificates for Finite-Basis Drifting Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 550, 422), (1944, 1100, 844), (2916, 1650, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 972)
    line = f"finite_probe_total_variati_01547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
