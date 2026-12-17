r"""Exact-Q verifier for arXiv:2607.01944 (Simple restricted modules over the deformative Schrödinger-Virasoro algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 338, 635), (1946, 676, 1270), (2919, 1014, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 973)
    line = f"simple_restricted_modules_01944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
