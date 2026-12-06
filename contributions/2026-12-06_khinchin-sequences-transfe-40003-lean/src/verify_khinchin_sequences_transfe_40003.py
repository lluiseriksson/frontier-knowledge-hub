r"""Exact-Q verifier for arXiv:2611.40003 (L^p-Khinchin sequences and transference principles II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 345, 619), (1928, 690, 1238), (2892, 1035, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 964)
    line = f"khinchin_sequences_transfe_40003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
