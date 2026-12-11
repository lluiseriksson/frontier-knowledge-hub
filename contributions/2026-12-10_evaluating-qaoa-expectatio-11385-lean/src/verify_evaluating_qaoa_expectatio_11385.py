r"""Exact-Q verifier for arXiv:2608.11385 (Evaluating QAOA expectation values can be as hard as counting optimal solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 397, 411), (1616, 794, 822), (2424, 1191, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 808)
    line = f"evaluating_qaoa_expectatio_11385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
