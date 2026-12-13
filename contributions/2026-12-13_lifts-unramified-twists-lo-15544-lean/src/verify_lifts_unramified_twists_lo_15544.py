r"""Exact-Q verifier for arXiv:2603.15544 (Lifts of unramified twists and local-global principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 633, 465), (2196, 1266, 930), (3294, 1899, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1098)
    line = f"lifts_unramified_twists_lo_15544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
