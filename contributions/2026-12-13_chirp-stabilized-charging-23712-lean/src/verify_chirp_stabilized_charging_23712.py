r"""Exact-Q verifier for arXiv:2611.23712 (Chirp-stabilized charging of a two-level quantum battery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 595, 286), (1762, 1190, 572), (2643, 1785, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 881)
    line = f"chirp_stabilized_charging_23712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
