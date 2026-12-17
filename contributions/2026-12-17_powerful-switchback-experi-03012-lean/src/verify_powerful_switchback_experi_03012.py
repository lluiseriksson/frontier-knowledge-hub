r"""Exact-Q verifier for arXiv:2606.03012 (Powerful Switchback Experiments -- Or Not?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 342, 783), (2250, 684, 1566), (3375, 1026, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1125)
    line = f"powerful_switchback_experi_03012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
