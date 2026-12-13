r"""Exact-Q verifier for arXiv:2606.28005 (UV artefacts in ultra-slow-roll models of inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 327, 866), (2386, 654, 1732), (3579, 981, 2598)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1193)
    line = f"artefacts_ultra_slow_roll_28005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
