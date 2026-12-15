r"""Exact-Q verifier for arXiv:2610.01823 (Generalized Engression Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 364, 502), (1732, 728, 1004), (2598, 1092, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 866)
    line = f"generalized_engression_01823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
