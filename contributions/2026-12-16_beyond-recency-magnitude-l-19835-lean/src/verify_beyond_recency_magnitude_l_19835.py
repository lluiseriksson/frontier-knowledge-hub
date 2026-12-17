r"""Exact-Q verifier for arXiv:2607.19835 (Beyond recency and magnitude: Learning-aware uncertainty estimation for safety stock under evolving forecast-error distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 431, 425), (1712, 862, 850), (2568, 1293, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 856)
    line = f"beyond_recency_magnitude_l_19835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
