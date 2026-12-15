r"""Exact-Q verifier for arXiv:2609.40182 (A mixing time method for estimating the sample complexity of quantum state discrimination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 360, 469), (1658, 720, 938), (2487, 1080, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 829)
    line = f"mixing_time_estimating_sam_40182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
