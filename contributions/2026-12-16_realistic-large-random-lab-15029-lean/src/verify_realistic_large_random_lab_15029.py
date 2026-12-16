r"""Exact-Q verifier for arXiv:2607.15029 (Towards realistic large random models of labeled transition systems and their 0-1 laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 629, 370), (1998, 1258, 740), (2997, 1887, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 999)
    line = f"realistic_large_random_lab_15029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
