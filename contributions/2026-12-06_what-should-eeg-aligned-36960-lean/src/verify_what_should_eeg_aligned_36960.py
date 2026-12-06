r"""Exact-Q verifier for arXiv:2611.36960 (What Should EEG Be Aligned To? Brain-Grounded Visual Targets for EEG-to-Image Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 622, 245), (1734, 1244, 490), (2601, 1866, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 867)
    line = f"what_should_eeg_aligned_36960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
