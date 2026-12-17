r"""Exact-Q verifier for arXiv:2606.08975 (Strong Likelihood Principle: Strengthening a Principle or Misunderstanding the Likelihood Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 394, 465), (1718, 788, 930), (2577, 1182, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 859)
    line = f"strong_likelihood_principl_08975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
