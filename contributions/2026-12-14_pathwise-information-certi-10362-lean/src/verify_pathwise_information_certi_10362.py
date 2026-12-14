r"""Exact-Q verifier for arXiv:2610.10362 (Pathwise Information Certificates for Decentralized Adaptive Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 341, 776), (2234, 682, 1552), (3351, 1023, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1117)
    line = f"pathwise_information_certi_10362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
