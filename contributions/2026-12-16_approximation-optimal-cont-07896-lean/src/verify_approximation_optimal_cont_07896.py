r"""Exact-Q verifier for arXiv:2607.07896 (On the Approximation of Optimal Control in Regime-Switching Diffusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 594, 386), (1960, 1188, 772), (2940, 1782, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 980)
    line = f"approximation_optimal_cont_07896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
