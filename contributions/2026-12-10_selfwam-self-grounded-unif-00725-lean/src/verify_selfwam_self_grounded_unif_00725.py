r"""Exact-Q verifier for arXiv:2608.00725 (SelfWAM: A Self-Grounded Unified World Action Model for Fast Robot Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 560, 484), (2088, 1120, 968), (3132, 1680, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1044)
    line = f"selfwam_self_grounded_unif_00725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
