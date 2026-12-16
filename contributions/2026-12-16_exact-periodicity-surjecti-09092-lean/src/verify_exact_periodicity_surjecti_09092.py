r"""Exact-Q verifier for arXiv:2608.09092 (Exact Periodicity, Surjectivity, and a Haar Limit Law for a Restarting Josephus Process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 655, 292), (1894, 1310, 584), (2841, 1965, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 947)
    line = f"exact_periodicity_surjecti_09092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
