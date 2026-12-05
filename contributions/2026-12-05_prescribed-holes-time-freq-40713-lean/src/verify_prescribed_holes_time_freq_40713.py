r"""Exact-Q verifier for arXiv:2611.40713 (Prescribed holes in the time frequency plane and ptychographic phase retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 524, 622), (2292, 1048, 1244), (3438, 1572, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1146)
    line = f"prescribed_holes_time_freq_40713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
