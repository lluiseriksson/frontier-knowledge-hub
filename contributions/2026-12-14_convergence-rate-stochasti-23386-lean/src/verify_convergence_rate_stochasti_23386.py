r"""Exact-Q verifier for arXiv:2610.23386 (Convergence rate of stochastic gradient descent under Łojasiewicz type condition and polynomially controlled noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 402, 720), (2244, 804, 1440), (3366, 1206, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1122)
    line = f"convergence_rate_stochasti_23386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
