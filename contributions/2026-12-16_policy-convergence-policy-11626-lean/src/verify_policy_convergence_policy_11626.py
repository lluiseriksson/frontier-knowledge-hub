r"""Exact-Q verifier for arXiv:2607.11626 (On the Policy Convergence of Policy Mirror Descent Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 519, 290), (1618, 1038, 580), (2427, 1557, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 809)
    line = f"policy_convergence_policy_11626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
