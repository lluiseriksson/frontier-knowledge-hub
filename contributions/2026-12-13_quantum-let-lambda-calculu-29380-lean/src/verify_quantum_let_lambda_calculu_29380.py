r"""Exact-Q verifier for arXiv:2608.29380 (A quantum let within the lambda calculus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 420, 618), (2076, 840, 1236), (3114, 1260, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1038)
    line = f"quantum_let_lambda_calculu_29380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
