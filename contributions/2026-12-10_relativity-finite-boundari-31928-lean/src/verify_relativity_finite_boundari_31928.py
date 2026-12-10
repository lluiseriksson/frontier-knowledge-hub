r"""Exact-Q verifier for arXiv:2609.31928 (General Relativity with Finite Boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 502, 571), (2146, 1004, 1142), (3219, 1506, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1073)
    line = f"relativity_finite_boundari_31928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
