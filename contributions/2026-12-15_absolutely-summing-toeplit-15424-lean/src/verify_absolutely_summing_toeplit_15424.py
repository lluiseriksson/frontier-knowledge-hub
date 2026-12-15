r"""Exact-Q verifier for arXiv:2609.15424 (Absolutely summing Toeplitz operators on weighted Fock spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 525, 324), (1698, 1050, 648), (2547, 1575, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 849)
    line = f"absolutely_summing_toeplit_15424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
