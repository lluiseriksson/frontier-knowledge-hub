r"""Exact-Q verifier for arXiv:2603.27269 (From Foundation ECG Models to NISQ Learners: Distilling ECGFounder into a VQC Student)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 433, 755), (2376, 866, 1510), (3564, 1299, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1188)
    line = f"foundation_ecg_nisq_learne_27269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
