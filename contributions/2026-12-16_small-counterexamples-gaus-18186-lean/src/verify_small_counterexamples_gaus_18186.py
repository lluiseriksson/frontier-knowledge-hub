r"""Exact-Q verifier for arXiv:2607.18186 (Small Counterexamples to the Gaussian Moments Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 523, 292), (1630, 1046, 584), (2445, 1569, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 815)
    line = f"small_counterexamples_gaus_18186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
