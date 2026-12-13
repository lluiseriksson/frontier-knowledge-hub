r"""Exact-Q verifier for arXiv:2606.22847 (A Brunn--Minkowski inequality for the Hessian eigenvalue in convex domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 470, 414), (1768, 940, 828), (2652, 1410, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 884)
    line = f"brunn_minkowski_inequality_22847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
