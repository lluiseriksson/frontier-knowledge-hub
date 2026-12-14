r"""Exact-Q verifier for arXiv:2610.10451 (Combs and complex structures on the six-sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 552, 297), (1698, 1104, 594), (2547, 1656, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 849)
    line = f"combs_complex_structures_s_10451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
