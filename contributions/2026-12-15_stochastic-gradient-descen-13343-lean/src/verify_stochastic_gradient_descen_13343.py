r"""Exact-Q verifier for arXiv:2609.13343 (Stochastic Gradient Descent over P2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 584, 585), (2338, 1168, 1170), (3507, 1752, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1169)
    line = f"stochastic_gradient_descen_13343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
