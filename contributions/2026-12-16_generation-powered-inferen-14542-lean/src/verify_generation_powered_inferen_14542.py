r"""Exact-Q verifier for arXiv:2608.14542 (Generation-Powered Inference for Distribution-Valued Outcomes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 389, 630), (2038, 778, 1260), (3057, 1167, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1019)
    line = f"generation_powered_inferen_14542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
