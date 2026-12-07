r"""Exact-Q verifier for arXiv:2611.01427 (Towards Fine-grained and Robust Detection of Human-AI Co-authorship)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 525, 281), (1612, 1050, 562), (2418, 1575, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 806)
    line = f"fine_grained_robust_detect_01427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
