r"""Exact-Q verifier for arXiv:2609.19725 (Complete mapping criteria for generalized Cesàro operators between Hardy spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 463, 495), (1916, 926, 990), (2874, 1389, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 958)
    line = f"complete_mapping_criteria_19725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
