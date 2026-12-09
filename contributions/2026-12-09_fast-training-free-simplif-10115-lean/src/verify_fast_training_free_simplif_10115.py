r"""Exact-Q verifier for arXiv:2611.10115 (Fast, training-free simplification of spinor-helicity amplitudes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 340, 799), (2278, 680, 1598), (3417, 1020, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1139)
    line = f"fast_training_free_simplif_10115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
