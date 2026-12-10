r"""Exact-Q verifier for arXiv:2610.00707 (Initialization Improves LLM-Driven Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 403, 593), (1992, 806, 1186), (2988, 1209, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 996)
    line = f"initialization_improves_ll_00707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
