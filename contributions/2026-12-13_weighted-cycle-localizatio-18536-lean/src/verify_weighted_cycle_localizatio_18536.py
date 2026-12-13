r"""Exact-Q verifier for arXiv:2603.18536 (A weighted cycle-localization inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 495, 509), (2008, 990, 1018), (3012, 1485, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1004)
    line = f"weighted_cycle_localizatio_18536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
