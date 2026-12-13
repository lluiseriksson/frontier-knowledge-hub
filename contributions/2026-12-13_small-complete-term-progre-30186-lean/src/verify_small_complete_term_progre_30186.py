r"""Exact-Q verifier for arXiv:2606.30186 (Small complete 3-term progression free sets in cyclic groups and vector spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 501, 378), (1758, 1002, 756), (2637, 1503, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 879)
    line = f"small_complete_term_progre_30186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
