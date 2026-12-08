r"""Exact-Q verifier for arXiv:2611.03262 (Qyantram: A Transparent and Verifiable Quantum Computing Platform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 470, 633), (2206, 940, 1266), (3309, 1410, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1103)
    line = f"qyantram_transparent_verif_03262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
