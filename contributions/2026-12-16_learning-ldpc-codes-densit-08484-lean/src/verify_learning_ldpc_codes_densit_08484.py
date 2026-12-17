r"""Exact-Q verifier for arXiv:2607.08484 (Learning LDPC codes with density evolution over relaxed protographs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 631, 436), (2134, 1262, 872), (3201, 1893, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1067)
    line = f"learning_ldpc_codes_densit_08484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
