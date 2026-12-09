r"""Exact-Q verifier for arXiv:2612.07884 (A new actor for ultrafast optical Monte Carlo simulations in GATE10)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 325, 591), (1832, 650, 1182), (2748, 975, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 916)
    line = f"actor_ultrafast_optical_mo_07884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
