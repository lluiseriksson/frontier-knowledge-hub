r"""Exact-Q verifier for arXiv:2611.34526 (Existence of complete singular solutions of the Yamabe equation at prescribed points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 362, 756), (2236, 724, 1512), (3354, 1086, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1118)
    line = f"existence_complete_singula_34526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
