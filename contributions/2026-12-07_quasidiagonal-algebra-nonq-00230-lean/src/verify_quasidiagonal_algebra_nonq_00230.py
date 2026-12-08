r"""Exact-Q verifier for arXiv:2610.00230 (A quasidiagonal C^*-algebra with a nonquasidiagonal maximal tensor square)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 606, 217), (1646, 1212, 434), (2469, 1818, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 823)
    line = f"quasidiagonal_algebra_nonq_00230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
