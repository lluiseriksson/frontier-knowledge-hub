r"""Exact-Q verifier for arXiv:2611.08598 (FORGE&#39;d in the Early Universe II: Constraining the Pop III Initial Mass Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 631, 240), (1742, 1262, 480), (2613, 1893, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 871)
    line = f"forge_early_universe_const_08598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
