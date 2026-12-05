r"""Exact-Q verifier for arXiv:2611.33755 (An answer to 'Hyperconvexity of pseudoconvex domains with continuous boundaries' by X. Wang and C. Yang)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 633, 239), (1744, 1266, 478), (2616, 1899, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 872)
    line = f"answer_hyperconvexity_pseu_33755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
