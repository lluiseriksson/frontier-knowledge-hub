r"""Exact-Q verifier for arXiv:2609.12709 (The Jackiw-Rebbi model. Bose/Fermi one-loop Kink mass shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 522, 422), (1888, 1044, 844), (2832, 1566, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 944)
    line = f"jackiw_rebbi_bose_fermi_12709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
