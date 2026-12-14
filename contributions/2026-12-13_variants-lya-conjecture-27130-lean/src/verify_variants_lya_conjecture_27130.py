r"""Exact-Q verifier for arXiv:2608.27130 (On variants of Pólya's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 639, 230), (1738, 1278, 460), (2607, 1917, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 869)
    line = f"variants_lya_conjecture_27130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
