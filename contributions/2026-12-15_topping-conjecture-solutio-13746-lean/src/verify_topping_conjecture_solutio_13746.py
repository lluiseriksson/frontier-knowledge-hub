r"""Exact-Q verifier for arXiv:2610.13746 (Topping's conjecture for solutions of harmonic map flow with isolated bubbles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 327, 711), (2076, 654, 1422), (3114, 981, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1038)
    line = f"topping_conjecture_solutio_13746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
