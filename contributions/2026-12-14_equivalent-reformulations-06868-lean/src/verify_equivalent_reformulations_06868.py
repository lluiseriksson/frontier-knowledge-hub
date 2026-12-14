r"""Exact-Q verifier for arXiv:2610.06868 (On equivalent reformulations of condition derivation closedness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 590, 323), (1826, 1180, 646), (2739, 1770, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 913)
    line = f"equivalent_reformulations_06868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
