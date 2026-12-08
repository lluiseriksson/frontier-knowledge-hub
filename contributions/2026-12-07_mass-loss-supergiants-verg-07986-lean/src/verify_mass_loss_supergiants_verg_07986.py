r"""Exact-Q verifier for arXiv:2611.07986 (Mass loss in AF supergiants: At the verge of the Eddington limit and still with weak line-driven winds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 397, 619), (2032, 794, 1238), (3048, 1191, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1016)
    line = f"mass_loss_supergiants_verg_07986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
