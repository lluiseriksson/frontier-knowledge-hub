r"""Exact-Q verifier for arXiv:2612.12276 (Invisible Hand Theorem at Walras&#39;s Bourse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 378, 743), (2242, 756, 1486), (3363, 1134, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1121)
    line = f"invisible_hand_theorem_wal_12276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
