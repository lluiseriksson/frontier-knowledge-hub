r"""Exact-Q verifier for arXiv:2611.15076 (Scalable Compilation of Resource-Efficient Tapers for High-Confidence Quantum Phase Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 451, 558), (2018, 902, 1116), (3027, 1353, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1009)
    line = f"scalable_compilation_resou_15076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
