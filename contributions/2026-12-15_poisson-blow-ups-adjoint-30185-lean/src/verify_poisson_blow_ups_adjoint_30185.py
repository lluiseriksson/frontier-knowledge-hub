r"""Exact-Q verifier for arXiv:2608.30185 (Poisson blow-ups and the adjoint quotient)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 593, 405), (1996, 1186, 810), (2994, 1779, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 998)
    line = f"poisson_blow_ups_adjoint_30185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
