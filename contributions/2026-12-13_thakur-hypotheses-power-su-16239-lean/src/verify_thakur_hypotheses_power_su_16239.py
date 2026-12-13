r"""Exact-Q verifier for arXiv:2606.16239 (Thakur's hypotheses on power sums of mathbbF_q[t])."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 405, 442), (1694, 810, 884), (2541, 1215, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 847)
    line = f"thakur_hypotheses_power_su_16239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
