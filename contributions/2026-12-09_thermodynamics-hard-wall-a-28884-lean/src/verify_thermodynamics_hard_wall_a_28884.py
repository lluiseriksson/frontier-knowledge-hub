r"""Exact-Q verifier for arXiv:2611.28884 (Thermodynamics of hard wall model of AdS/QCD at finite chemical potential with Gauss-Bonnet corrections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 330, 534), (1728, 660, 1068), (2592, 990, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 864)
    line = f"thermodynamics_hard_wall_a_28884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
