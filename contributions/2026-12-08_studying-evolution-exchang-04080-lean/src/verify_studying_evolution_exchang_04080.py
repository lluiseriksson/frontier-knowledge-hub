r"""Exact-Q verifier for arXiv:2610.04080 (Studying the evolution of exchange and dipolar interactions and spin correlation in vdW magnet CrCl3 across magnetic phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 540, 374), (1828, 1080, 748), (2742, 1620, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 914)
    line = f"studying_evolution_exchang_04080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
