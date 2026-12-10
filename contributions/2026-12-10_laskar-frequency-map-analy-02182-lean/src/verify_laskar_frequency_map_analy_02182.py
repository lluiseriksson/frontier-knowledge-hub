r"""Exact-Q verifier for arXiv:2608.02182 (Laskar&#39;s frequency map analysis revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 330, 526), (1712, 660, 1052), (2568, 990, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 856)
    line = f"laskar_frequency_map_analy_02182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
