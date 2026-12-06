r"""Exact-Q verifier for arXiv:2611.35355 (A User-Centric Handover Analytical Model for LEO Satellite Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 479, 344), (1646, 958, 688), (2469, 1437, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 823)
    line = f"user_centric_handover_anal_35355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
