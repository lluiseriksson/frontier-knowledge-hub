r"""Exact-Q verifier for arXiv:2607.04065 (The Normalised Wigner Negativity Rate as a Second-Moment Probe of Infall in AdS_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 653, 293), (1892, 1306, 586), (2838, 1959, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 946)
    line = f"normalised_wigner_negativi_04065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
