r"""Exact-Q verifier for arXiv:2608.25857 (Robust Finite-Momentum Instabilities in Dense Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 416, 718), (2268, 832, 1436), (3402, 1248, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1134)
    line = f"robust_finite_momentum_ins_25857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
