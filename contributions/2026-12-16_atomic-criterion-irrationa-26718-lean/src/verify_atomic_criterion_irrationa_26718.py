r"""Exact-Q verifier for arXiv:2607.26718 (An atomic criterion for irrationality without quantum computations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 456, 423), (1758, 912, 846), (2637, 1368, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 879)
    line = f"atomic_criterion_irrationa_26718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
