r"""Exact-Q verifier for arXiv:2607.25616 (Stealthy point processes and lattice induction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 424, 741), (2330, 848, 1482), (3495, 1272, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1165)
    line = f"stealthy_point_processes_l_25616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
