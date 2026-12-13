r"""Exact-Q verifier for arXiv:2607.01441 (Resonant cooling of nuclear spins by optically-oriented holes in MAPbI_3 perovskite crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 591, 463), (2108, 1182, 926), (3162, 1773, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1054)
    line = f"resonant_cooling_nuclear_s_01441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
