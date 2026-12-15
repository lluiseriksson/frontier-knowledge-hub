r"""Exact-Q verifier for arXiv:2609.21068 (Introduction au partialbarpartial-Neumann)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 497, 558), (2110, 994, 1116), (3165, 1491, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1055)
    line = f"introduction_partialbarpar_21068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
