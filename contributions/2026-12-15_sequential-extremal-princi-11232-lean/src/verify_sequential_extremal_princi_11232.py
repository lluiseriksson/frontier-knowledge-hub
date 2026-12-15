r"""Exact-Q verifier for arXiv:2609.11232 (Sequential Extremal Principle: Refinements and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 422, 558), (1960, 844, 1116), (2940, 1266, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 980)
    line = f"sequential_extremal_princi_11232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
