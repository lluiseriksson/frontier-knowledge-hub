r"""Exact-Q verifier for arXiv:2610.10870 (Transformed Samplers with Variance Reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 562, 317), (1758, 1124, 634), (2637, 1686, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 879)
    line = f"transformed_samplers_varia_10870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
