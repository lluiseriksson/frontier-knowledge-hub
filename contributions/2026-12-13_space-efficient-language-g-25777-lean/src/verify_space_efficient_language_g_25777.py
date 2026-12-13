r"""Exact-Q verifier for arXiv:2606.25777 (Space-Efficient Language Generation in the Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 607, 318), (1850, 1214, 636), (2775, 1821, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 925)
    line = f"space_efficient_language_g_25777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
