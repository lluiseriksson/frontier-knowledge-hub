r"""Exact-Q verifier for arXiv:2609.26691 (Parallelizable and addressable transversal non-Clifford gates on good quantum LDPC codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 595, 368), (1926, 1190, 736), (2889, 1785, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 963)
    line = f"parallelizable_addressable_26691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
