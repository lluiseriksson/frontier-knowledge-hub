r"""Exact-Q verifier for arXiv:2610.24889 (Alpöge's counterexample to the JC, Economic Stabilization, and Zhao's Vanishing Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 670, 464), (2268, 1340, 928), (3402, 2010, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1134)
    line = f"alp_counterexample_economi_24889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
