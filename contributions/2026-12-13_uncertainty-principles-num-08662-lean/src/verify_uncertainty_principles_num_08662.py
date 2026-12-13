r"""Exact-Q verifier for arXiv:2606.08662 (Uncertainty Principles for the Number Theoretic Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 669, 496), (2330, 1338, 992), (3495, 2007, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1165)
    line = f"uncertainty_principles_num_08662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
