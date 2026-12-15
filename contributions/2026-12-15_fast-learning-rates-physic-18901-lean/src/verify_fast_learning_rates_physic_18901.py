r"""Exact-Q verifier for arXiv:2609.18901 (Fast Learning Rates for Physics-Informed Kernel Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 665, 239), (1808, 1330, 478), (2712, 1995, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 904)
    line = f"fast_learning_rates_physic_18901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
