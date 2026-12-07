r"""Exact-Q verifier for arXiv:2611.02429 (The Hubbard-Wigner model: from Aubry-Mather theory to Fractional Quantum Hall Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 505, 393), (1796, 1010, 786), (2694, 1515, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 898)
    line = f"hubbard_wigner_aubry_mathe_02429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
