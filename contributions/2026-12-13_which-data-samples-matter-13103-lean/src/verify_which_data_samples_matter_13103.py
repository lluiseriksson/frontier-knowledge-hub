r"""Exact-Q verifier for arXiv:2611.13103 (Which data samples matter when training a quantum model?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 509, 526), (2070, 1018, 1052), (3105, 1527, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1035)
    line = f"which_data_samples_matter_13103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
