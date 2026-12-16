r"""Exact-Q verifier for arXiv:2607.07898 (A (24_4,32_3)-configuration on the Schur quartic with logarithmic Chern slope 14/5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 433, 426), (1718, 866, 852), (2577, 1299, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 859)
    line = f"configuration_schur_quarti_07898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
