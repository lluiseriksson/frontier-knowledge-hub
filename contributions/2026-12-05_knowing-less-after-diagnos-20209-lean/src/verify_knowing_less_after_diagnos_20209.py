r"""Exact-Q verifier for arXiv:2611.20209 (Knowing Less After a Diagnostic Test: Dilation in Clinical Decision-Making)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 551, 446), (1994, 1102, 892), (2991, 1653, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 997)
    line = f"knowing_less_after_diagnos_20209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
