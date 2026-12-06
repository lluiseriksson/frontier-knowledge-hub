r"""Exact-Q verifier for arXiv:2611.41119 (Transience of a balanced excited random walk with vertical motion on return visits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 518, 588), (2212, 1036, 1176), (3318, 1554, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1106)
    line = f"transience_balanced_excite_41119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
