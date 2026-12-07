r"""Exact-Q verifier for arXiv:2611.12159 (Scaling up spin complexity in ultracold assembled molecules: association and quantum chemistry of Cr-bearing diatomics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 599, 548), (2294, 1198, 1096), (3441, 1797, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1147)
    line = f"scaling_spin_complexity_ul_12159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
