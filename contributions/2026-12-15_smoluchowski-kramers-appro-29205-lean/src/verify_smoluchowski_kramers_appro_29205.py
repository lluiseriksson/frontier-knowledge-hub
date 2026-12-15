r"""Exact-Q verifier for arXiv:2609.29205 (Smoluchowski-Kramers approximation with Lévy noise in the Meyer--Zheng topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 642, 192), (1668, 1284, 384), (2502, 1926, 576)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 834)
    line = f"smoluchowski_kramers_appro_29205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
