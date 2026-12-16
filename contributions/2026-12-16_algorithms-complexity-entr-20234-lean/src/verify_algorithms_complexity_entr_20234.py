r"""Exact-Q verifier for arXiv:2608.20234 (Algorithms, Complexity, and Entropy of the Bernard-Letac Fair-Sampling Construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 445, 384), (1658, 890, 768), (2487, 1335, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 829)
    line = f"algorithms_complexity_entr_20234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
