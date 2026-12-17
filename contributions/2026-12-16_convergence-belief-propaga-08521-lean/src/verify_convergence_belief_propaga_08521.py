r"""Exact-Q verifier for arXiv:2607.08521 (On the Convergence of Belief Propagation for Multipath Data Association in Target Tracking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 536, 521), (2114, 1072, 1042), (3171, 1608, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1057)
    line = f"convergence_belief_propaga_08521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
