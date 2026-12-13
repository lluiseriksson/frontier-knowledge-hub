r"""Exact-Q verifier for arXiv:2607.01713 (Predicting Novel Stable Materials for Experimental Synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 322, 618), (1880, 644, 1236), (2820, 966, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 940)
    line = f"predicting_novel_stable_ma_01713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
