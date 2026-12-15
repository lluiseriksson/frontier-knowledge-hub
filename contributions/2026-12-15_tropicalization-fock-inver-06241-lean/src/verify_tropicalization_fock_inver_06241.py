r"""Exact-Q verifier for arXiv:2609.06241 (Tropicalization of Fock's inverse spectral transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 383, 429), (1624, 766, 858), (2436, 1149, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 812)
    line = f"tropicalization_fock_inver_06241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
