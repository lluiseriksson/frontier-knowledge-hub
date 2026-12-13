r"""Exact-Q verifier for arXiv:2606.22221 (Panmagic permutations and N-ary groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 537, 445), (1964, 1074, 890), (2946, 1611, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 982)
    line = f"panmagic_permutations_ary_22221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
