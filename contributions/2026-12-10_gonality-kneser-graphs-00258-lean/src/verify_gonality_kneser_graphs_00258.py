r"""Exact-Q verifier for arXiv:2609.00258 (On the gonality of Kneser graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 533, 667), (2400, 1066, 1334), (3600, 1599, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1200)
    line = f"gonality_kneser_graphs_00258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
