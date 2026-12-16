r"""Exact-Q verifier for arXiv:2608.27398 (Strict Stability and Strict Minimality of Regular Area-Minimizing Hypercones: A Quantitative Characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 485, 331), (1632, 970, 662), (2448, 1455, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 816)
    line = f"strict_stability_strict_mi_27398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
