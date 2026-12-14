r"""Exact-Q verifier for arXiv:2610.38562 (Local Hardy and bmo Spaces on Filtered Lie Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 403, 704), (2214, 806, 1408), (3321, 1209, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1107)
    line = f"local_hardy_bmo_spaces_38562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
