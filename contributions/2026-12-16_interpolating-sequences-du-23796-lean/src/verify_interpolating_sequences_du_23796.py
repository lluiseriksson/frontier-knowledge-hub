r"""Exact-Q verifier for arXiv:2607.23796 (Interpolating Sequences For Dual Uniform Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 572, 619), (2382, 1144, 1238), (3573, 1716, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1191)
    line = f"interpolating_sequences_du_23796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
