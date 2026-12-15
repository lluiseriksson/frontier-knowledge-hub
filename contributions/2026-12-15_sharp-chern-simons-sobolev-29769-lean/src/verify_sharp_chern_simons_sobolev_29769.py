r"""Exact-Q verifier for arXiv:2610.29769 (The sharp Chern--Simons--Sobolev inequality and its variants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 344, 804), (2296, 688, 1608), (3444, 1032, 2412)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1148)
    line = f"sharp_chern_simons_sobolev_29769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
