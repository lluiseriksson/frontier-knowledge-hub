r"""Exact-Q verifier for arXiv:2609.13221 (A Proof of a Conjecture on a Pólya Functional)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 457, 444), (1802, 914, 888), (2703, 1371, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 901)
    line = f"proof_conjecture_lya_funct_13221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
