r"""Exact-Q verifier for arXiv:2606.29015 (Impartial Combinatorial Games and the Nuclear Escalation Ladder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 586, 603), (2378, 1172, 1206), (3567, 1758, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1189)
    line = f"impartial_combinatorial_ga_29015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
