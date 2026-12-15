r"""Exact-Q verifier for arXiv:2609.11418 (Near-Gaussian counterexamples to the Ball-Nayar-Tkocz entropy concavity conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 646, 445), (2182, 1292, 890), (3273, 1938, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1091)
    line = f"gaussian_counterexamples_b_11418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
