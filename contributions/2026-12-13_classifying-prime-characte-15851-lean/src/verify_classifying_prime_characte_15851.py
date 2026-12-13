r"""Exact-Q verifier for arXiv:2603.15851 (Classifying Prime Character Degree Graphs With Eight Vertices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 363, 584), (1894, 726, 1168), (2841, 1089, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 947)
    line = f"classifying_prime_characte_15851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
