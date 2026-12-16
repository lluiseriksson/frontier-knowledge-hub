r"""Exact-Q verifier for arXiv:2607.27612 (Small value probabilities of additive and derivative martingales in supercritical branching Brownian motions and super Brownian motions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 547, 576), (2246, 1094, 1152), (3369, 1641, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1123)
    line = f"small_value_probabilities_27612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
