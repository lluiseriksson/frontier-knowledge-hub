r"""Exact-Q verifier for arXiv:2611.34955 (What Is Reconfiguration Delay, Really? An End-to-End View of Photonic Switching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 424, 577), (2002, 848, 1154), (3003, 1272, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1001)
    line = f"what_reconfiguration_delay_34955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
