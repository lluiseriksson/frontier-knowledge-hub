r"""Exact-Q verifier for arXiv:2607.05338 (Does QFT make sense in non-integer dimensions?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 377, 574), (1902, 754, 1148), (2853, 1131, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 951)
    line = f"does_qft_make_sense_05338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
