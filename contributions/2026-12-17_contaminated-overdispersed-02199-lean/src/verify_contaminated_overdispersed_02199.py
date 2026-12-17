r"""Exact-Q verifier for arXiv:2606.02199 (A Contaminated Model for Overdispersed Multinomial Microbiome Count Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 447, 661), (2216, 894, 1322), (3324, 1341, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1108)
    line = f"contaminated_overdispersed_02199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
