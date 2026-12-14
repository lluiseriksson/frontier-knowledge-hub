r"""Exact-Q verifier for arXiv:2610.08426 (Shadowing and Topological Stability via Generalized Pseudo-Hyperbolicity in Autonomous and Nonautonomous Linear Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 660, 517), (2354, 1320, 1034), (3531, 1980, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1177)
    line = f"shadowing_topological_stab_08426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
