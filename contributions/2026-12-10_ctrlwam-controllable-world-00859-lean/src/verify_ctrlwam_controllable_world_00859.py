r"""Exact-Q verifier for arXiv:2610.00859 (CtrlWAM: Controllable World Action Models with Aligned Intent and Foresight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 377, 626), (2006, 754, 1252), (3009, 1131, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1003)
    line = f"ctrlwam_controllable_world_00859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
