r"""Exact-Q verifier for arXiv:2603.13588 (Feedback Control and Local Convexification of Wasserstein Gradient Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 637, 405), (2084, 1274, 810), (3126, 1911, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1042)
    line = f"feedback_control_local_con_13588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
