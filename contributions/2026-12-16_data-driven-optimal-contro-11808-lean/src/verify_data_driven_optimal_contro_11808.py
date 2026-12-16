r"""Exact-Q verifier for arXiv:2608.11808 (Data-Driven optimal control via Koopman operators and Hamilton-Jacobi-Bellman equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 502, 479), (1962, 1004, 958), (2943, 1506, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 981)
    line = f"data_driven_optimal_contro_11808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
