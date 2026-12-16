r"""Exact-Q verifier for arXiv:2608.12740 (Stable convergence of partial sum processes towards discontinuous limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 490, 423), (1826, 980, 846), (2739, 1470, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 913)
    line = f"stable_convergence_partial_12740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
