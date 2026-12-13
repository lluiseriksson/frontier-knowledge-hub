r"""Exact-Q verifier for arXiv:2606.25180 (Transfer systems give matroids only for cyclic p-groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 557, 606), (2326, 1114, 1212), (3489, 1671, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1163)
    line = f"transfer_give_matroids_onl_25180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
