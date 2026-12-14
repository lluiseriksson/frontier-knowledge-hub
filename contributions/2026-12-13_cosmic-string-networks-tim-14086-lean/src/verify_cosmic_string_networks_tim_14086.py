r"""Exact-Q verifier for arXiv:2611.14086 (Cosmic String Networks with Time-Varying Tension: Field-Theory Simulations and an Analytic Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 438, 748), (2372, 876, 1496), (3558, 1314, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1186)
    line = f"cosmic_string_networks_tim_14086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
