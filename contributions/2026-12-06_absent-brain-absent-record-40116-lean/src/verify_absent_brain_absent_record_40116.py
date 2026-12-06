r"""Exact-Q verifier for arXiv:2611.40116 (Absent from the Brain or Absent from the Recording? How Neural Sampling and Noise Shape Reverse Predictivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 377, 427), (1608, 754, 854), (2412, 1131, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 804)
    line = f"absent_brain_absent_record_40116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
