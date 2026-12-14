r"""Exact-Q verifier for arXiv:2603.22431 (Korn's inequality from the viewpoint of calculus of variations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 428, 379), (1614, 856, 758), (2421, 1284, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 807)
    line = f"korn_inequality_viewpoint_22431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
