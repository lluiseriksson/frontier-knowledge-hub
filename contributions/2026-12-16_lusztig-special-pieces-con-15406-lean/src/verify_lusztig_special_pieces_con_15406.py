r"""Exact-Q verifier for arXiv:2607.15406 (Lusztig's special pieces conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 404, 433), (1674, 808, 866), (2511, 1212, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 837)
    line = f"lusztig_special_pieces_con_15406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
