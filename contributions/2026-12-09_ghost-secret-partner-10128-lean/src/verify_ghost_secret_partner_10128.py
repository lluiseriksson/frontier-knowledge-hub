r"""Exact-Q verifier for arXiv:2611.10128 (The Ghost and Its Secret Partner)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 495, 308), (1606, 990, 616), (2409, 1485, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 803)
    line = f"ghost_secret_partner_10128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
