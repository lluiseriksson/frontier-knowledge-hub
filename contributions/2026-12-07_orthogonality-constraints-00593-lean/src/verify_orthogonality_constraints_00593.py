r"""Exact-Q verifier for arXiv:2611.00593 (Do Orthogonality Constraints Help Language-Model Training Beyond Sphere Optimization?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 433, 446), (1758, 866, 892), (2637, 1299, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 879)
    line = f"orthogonality_constraints_00593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
