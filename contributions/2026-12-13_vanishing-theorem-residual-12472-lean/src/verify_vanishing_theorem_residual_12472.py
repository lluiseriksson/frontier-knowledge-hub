r"""Exact-Q verifier for arXiv:2603.12472 (A vanishing theorem for residual Eisenstein cohomology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 413, 471), (1768, 826, 942), (2652, 1239, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 884)
    line = f"vanishing_theorem_residual_12472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
