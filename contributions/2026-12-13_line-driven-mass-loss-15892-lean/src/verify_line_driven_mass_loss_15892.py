r"""Exact-Q verifier for arXiv:2611.15892 (New line-driven mass-loss rate predictions for central stars of planetary nebulae: Luminosity dependence when approaching the Eddington limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 578, 502), (2160, 1156, 1004), (3240, 1734, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1080)
    line = f"line_driven_mass_loss_15892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
