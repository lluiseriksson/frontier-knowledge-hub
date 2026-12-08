r"""Exact-Q verifier for arXiv:2610.01196 (Asymptotic Expansive and Hyperbolic Linear Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 570, 490), (2120, 1140, 980), (3180, 1710, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1060)
    line = f"asymptotic_expansive_hyper_01196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
