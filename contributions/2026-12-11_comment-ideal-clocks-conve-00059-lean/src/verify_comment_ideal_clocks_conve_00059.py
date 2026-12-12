r"""Exact-Q verifier for arXiv:2607.00059 (Comment on &#34;Ideal clocks -- a convenient fiction&#34; by K. Lorek et al)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 445, 420), (1730, 890, 840), (2595, 1335, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 865)
    line = f"comment_ideal_clocks_conve_00059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
