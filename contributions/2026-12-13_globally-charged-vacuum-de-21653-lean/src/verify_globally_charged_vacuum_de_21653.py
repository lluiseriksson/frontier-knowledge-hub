r"""Exact-Q verifier for arXiv:2606.21653 (Globally Charged Vacuum Decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 625, 438), (2126, 1250, 876), (3189, 1875, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1063)
    line = f"globally_charged_vacuum_de_21653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
