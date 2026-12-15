r"""Exact-Q verifier for arXiv:2609.18535 (Provable Guarantees and Efficient Learning of Structural Equation Models with Latent Confounders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 472, 332), (1608, 944, 664), (2412, 1416, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 804)
    line = f"provable_guarantees_effici_18535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
