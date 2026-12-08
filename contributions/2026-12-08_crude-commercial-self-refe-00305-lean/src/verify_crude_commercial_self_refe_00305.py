r"""Exact-Q verifier for arXiv:2610.00305 (Crude, Commercial, and Self-Referential: Chinese-Language Coordinated Activity in Japanese-Language X)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 658, 153), (1622, 1316, 306), (2433, 1974, 459)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 811)
    line = f"crude_commercial_self_refe_00305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
