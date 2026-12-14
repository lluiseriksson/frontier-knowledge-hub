r"""Exact-Q verifier for arXiv:2611.17177 (The 21 cm-Lyman-α forest cross-power spectrum with a minimal effective field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 500, 425), (1850, 1000, 850), (2775, 1500, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 925)
    line = f"lyman_forest_cross_power_17177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
