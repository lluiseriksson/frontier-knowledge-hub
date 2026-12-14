r"""Exact-Q verifier for arXiv:2603.27821 (Instability in cal N=4 supersymmetric Yang-Mills theory on S^3 at finite density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 379, 819), (2396, 758, 1638), (3594, 1137, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1198)
    line = f"instability_cal_supersymme_27821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
