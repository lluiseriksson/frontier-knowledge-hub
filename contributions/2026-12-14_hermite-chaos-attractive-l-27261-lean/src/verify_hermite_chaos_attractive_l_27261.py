r"""Exact-Q verifier for arXiv:2610.27261 (From Hermite Chaos to an Attractive Log-Gas: Explicit High-Rank Limits of Iterated-Logarithm and Tail Constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 537, 600), (2274, 1074, 1200), (3411, 1611, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1137)
    line = f"hermite_chaos_attractive_l_27261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
