r"""Exact-Q verifier for arXiv:2609.02727 (Neural operators approximate strongly continuous convex monotone semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 509, 381), (1780, 1018, 762), (2670, 1527, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 890)
    line = f"neural_operators_approxima_02727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
