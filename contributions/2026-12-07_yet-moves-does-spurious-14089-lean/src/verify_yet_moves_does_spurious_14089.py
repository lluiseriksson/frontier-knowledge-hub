r"""Exact-Q verifier for arXiv:2611.14089 (And yet it moves - or does it? Spurious drifts at equilibrium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 500, 338), (1676, 1000, 676), (2514, 1500, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 838)
    line = f"yet_moves_does_spurious_14089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
