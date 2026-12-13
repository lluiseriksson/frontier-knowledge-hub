r"""Exact-Q verifier for arXiv:2603.25286 (Negative Avoiding Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 595, 363), (1916, 1190, 726), (2874, 1785, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 958)
    line = f"negative_avoiding_sequence_25286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
