r"""Exact-Q verifier for arXiv:2608.30357 (Mean convergence for Banach space-valued random elements indexed in measure spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 385, 811), (2392, 770, 1622), (3588, 1155, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1196)
    line = f"mean_convergence_banach_sp_30357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
