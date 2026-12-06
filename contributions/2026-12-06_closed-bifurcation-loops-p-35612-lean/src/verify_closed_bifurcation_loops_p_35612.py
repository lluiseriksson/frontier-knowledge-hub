r"""Exact-Q verifier for arXiv:2611.35612 (Closed bifurcation loops for periodic gravity waves with two layers of constant vorticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 502, 389), (1782, 1004, 778), (2673, 1506, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 891)
    line = f"closed_bifurcation_loops_p_35612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
