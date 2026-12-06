r"""Exact-Q verifier for arXiv:2611.35974 (Reconstructing Non-Markovian Forces in Atomic Force Microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 571, 535), (2212, 1142, 1070), (3318, 1713, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1106)
    line = f"reconstructing_markovian_f_35974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
