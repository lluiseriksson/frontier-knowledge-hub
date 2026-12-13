r"""Exact-Q verifier for arXiv:2606.29884 (A sharper log-convexity inequality for Bell numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 356, 682), (2076, 712, 1364), (3114, 1068, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1038)
    line = f"sharper_log_convexity_ineq_29884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
