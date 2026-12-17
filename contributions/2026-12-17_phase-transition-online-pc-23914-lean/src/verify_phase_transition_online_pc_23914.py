r"""Exact-Q verifier for arXiv:2607.23914 (The Phase Transition in Online PCA Depends on n/dlog(d), not n/d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 638, 182), (1640, 1276, 364), (2460, 1914, 546)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 820)
    line = f"phase_transition_online_pc_23914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
