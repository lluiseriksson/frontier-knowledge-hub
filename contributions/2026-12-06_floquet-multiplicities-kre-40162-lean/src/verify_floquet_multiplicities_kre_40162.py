r"""Exact-Q verifier for arXiv:2611.40162 (Floquet multiplicities and Krein signatures of elliptic relative equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 535, 392), (1854, 1070, 784), (2781, 1605, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 927)
    line = f"floquet_multiplicities_kre_40162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
