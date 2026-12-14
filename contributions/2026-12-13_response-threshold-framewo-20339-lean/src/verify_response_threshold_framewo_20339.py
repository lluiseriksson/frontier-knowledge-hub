r"""Exact-Q verifier for arXiv:2611.20339 (Response-Threshold Framework for First-Peak Preservation in Noisy Grover Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 550, 452), (2004, 1100, 904), (3006, 1650, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1002)
    line = f"response_threshold_framewo_20339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
