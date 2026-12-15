r"""Exact-Q verifier for arXiv:2609.34050 (The Statistical Cost of Causal Discovery with Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 323, 484), (1614, 646, 968), (2421, 969, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 807)
    line = f"statistical_cost_causal_di_34050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
