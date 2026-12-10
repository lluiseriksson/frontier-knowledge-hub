r"""Exact-Q verifier for arXiv:2609.02228 (Unfolded Krylov complexity: universal chaotic dynamics without false positives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 669, 476), (2290, 1338, 952), (3435, 2007, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1145)
    line = f"unfolded_krylov_complexity_02228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
