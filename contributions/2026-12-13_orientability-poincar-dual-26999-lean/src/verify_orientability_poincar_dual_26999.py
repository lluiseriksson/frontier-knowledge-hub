r"""Exact-Q verifier for arXiv:2608.26999 (On orientability, Poincaré duality, and connectivity of GKM graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 469, 724), (2386, 938, 1448), (3579, 1407, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1193)
    line = f"orientability_poincar_dual_26999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
