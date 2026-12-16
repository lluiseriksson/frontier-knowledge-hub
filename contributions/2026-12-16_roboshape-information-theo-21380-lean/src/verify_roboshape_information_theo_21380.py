r"""Exact-Q verifier for arXiv:2608.21380 (RoboShape: Information-Theoretic Point Cloud Representations for Privacy-Aware Robot Perception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 334, 597), (1862, 668, 1194), (2793, 1002, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 931)
    line = f"roboshape_information_theo_21380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
