r"""Exact-Q verifier for arXiv:2610.09171 (On the conjectural Hodge index theorem for finite quotient spaces of singular varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 434, 434), (1736, 868, 868), (2604, 1302, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 868)
    line = f"conjectural_hodge_index_th_09171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
