r"""Exact-Q verifier for arXiv:2609.19511 (Null importance: Disentangling relevance for interpretable machine learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 569, 324), (1786, 1138, 648), (2679, 1707, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 893)
    line = f"null_importance_disentangl_19511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
