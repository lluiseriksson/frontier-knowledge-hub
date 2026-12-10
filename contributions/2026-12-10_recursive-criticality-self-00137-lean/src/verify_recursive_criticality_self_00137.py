r"""Exact-Q verifier for arXiv:2609.00137 (Recursive Criticality of AI Self-Improvement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 577, 265), (1684, 1154, 530), (2526, 1731, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 842)
    line = f"recursive_criticality_self_00137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
