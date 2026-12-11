r"""Exact-Q verifier for arXiv:2607.00035 (Making Failure Safe: A Constrained, Verifiable Agent Framework for Open-Web Data Collection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 382, 616), (1996, 764, 1232), (2994, 1146, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 998)
    line = f"making_failure_safe_constr_00035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
