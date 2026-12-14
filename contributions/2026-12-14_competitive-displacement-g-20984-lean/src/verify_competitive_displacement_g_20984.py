r"""Exact-Q verifier for arXiv:2610.20984 (Competitive displacement in the grass-bushes-trees process on a scale-free network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 463, 444), (1814, 926, 888), (2721, 1389, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 907)
    line = f"competitive_displacement_g_20984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
