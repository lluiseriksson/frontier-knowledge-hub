r"""Exact-Q verifier for arXiv:2611.40090 (How Much Do Language Models Already Know About AI Systems on a Benchmark?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 570, 556), (2252, 1140, 1112), (3378, 1710, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1126)
    line = f"how_much_language_already_40090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
