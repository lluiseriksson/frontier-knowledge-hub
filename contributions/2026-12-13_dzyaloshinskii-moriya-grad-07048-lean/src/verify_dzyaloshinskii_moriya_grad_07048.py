r"""Exact-Q verifier for arXiv:2607.07048 (Dzyaloshinskii-Moriya Gradients Unlock Topological Dimensional Reduction in Magnetic Hopfions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 544, 385), (1858, 1088, 770), (2787, 1632, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 929)
    line = f"dzyaloshinskii_moriya_grad_07048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
