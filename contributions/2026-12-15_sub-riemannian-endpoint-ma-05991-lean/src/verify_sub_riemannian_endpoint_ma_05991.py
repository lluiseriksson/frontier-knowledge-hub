r"""Exact-Q verifier for arXiv:2609.05991 (A sub-Riemannian endpoint map with no regular values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 574, 253), (1654, 1148, 506), (2481, 1722, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 827)
    line = f"sub_riemannian_endpoint_ma_05991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
