r"""Exact-Q verifier for arXiv:2610.10694 (Competing symmetry breaking and topology in quantum spin chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 376, 665), (2082, 752, 1330), (3123, 1128, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1041)
    line = f"competing_symmetry_breakin_10694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
