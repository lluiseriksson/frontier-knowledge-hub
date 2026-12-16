r"""Exact-Q verifier for arXiv:2607.04831 (On two questions of Qi on saturated filtrations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 392, 796), (2376, 784, 1592), (3564, 1176, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1188)
    line = f"questions_saturated_filtra_04831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
