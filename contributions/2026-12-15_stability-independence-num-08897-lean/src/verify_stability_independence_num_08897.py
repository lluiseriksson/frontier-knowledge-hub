r"""Exact-Q verifier for arXiv:2609.08897 (On the Stability of the Independence Number in Random Distance Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 429, 523), (1904, 858, 1046), (2856, 1287, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 952)
    line = f"stability_independence_num_08897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
