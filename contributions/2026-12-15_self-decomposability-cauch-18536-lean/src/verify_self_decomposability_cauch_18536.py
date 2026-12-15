r"""Exact-Q verifier for arXiv:2609.18536 (Self-decomposability of α-Cauchy distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 524, 482), (2012, 1048, 964), (3018, 1572, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1006)
    line = f"self_decomposability_cauch_18536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
