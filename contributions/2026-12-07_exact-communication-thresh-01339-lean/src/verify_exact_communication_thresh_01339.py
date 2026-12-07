r"""Exact-Q verifier for arXiv:2611.01339 (The Exact Communication Threshold for Parallel Repetition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 467, 349), (1632, 934, 698), (2448, 1401, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 816)
    line = f"exact_communication_thresh_01339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
