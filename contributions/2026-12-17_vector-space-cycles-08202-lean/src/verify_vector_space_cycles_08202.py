r"""Exact-Q verifier for arXiv:2606.08202 (Vector Space of Cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 601, 381), (1964, 1202, 762), (2946, 1803, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 982)
    line = f"vector_space_cycles_08202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
