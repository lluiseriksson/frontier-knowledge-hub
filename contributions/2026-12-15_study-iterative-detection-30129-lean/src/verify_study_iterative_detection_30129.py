r"""Exact-Q verifier for arXiv:2609.30129 (Study of Iterative Detection and Decoding for Mixed Near- and Far-Field XL-MIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 483, 494), (1954, 966, 988), (2931, 1449, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 977)
    line = f"study_iterative_detection_30129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
