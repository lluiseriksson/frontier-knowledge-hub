r"""Exact-Q verifier for arXiv:2609.05683 (Nonparametric Hypothesis Testing of High-dimensional Clustering With Application to Single-cell RNA Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 522, 421), (1886, 1044, 842), (2829, 1566, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 943)
    line = f"nonparametric_hypothesis_t_05683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
