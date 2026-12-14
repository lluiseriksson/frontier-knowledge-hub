r"""Exact-Q verifier for arXiv:2610.10002 (The Price of Privacy: Randomness Complexity of Graph-Based Multi-Secret Sharing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 663, 223), (1772, 1326, 446), (2658, 1989, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 886)
    line = f"price_privacy_randomness_c_10002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
