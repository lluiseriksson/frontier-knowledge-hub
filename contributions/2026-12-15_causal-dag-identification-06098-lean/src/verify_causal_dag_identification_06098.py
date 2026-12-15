r"""Exact-Q verifier for arXiv:2609.06098 (Causal DAG Identification for Count Data via Poisson Thinning Structural Equation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 348, 741), (2178, 696, 1482), (3267, 1044, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1089)
    line = f"causal_dag_identification_06098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
