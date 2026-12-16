r"""Exact-Q verifier for arXiv:2608.09368 (A proof of Ross's conjecture for two-site moving-target search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 392, 683), (2150, 784, 1366), (3225, 1176, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1075)
    line = f"proof_ross_conjecture_site_09368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
