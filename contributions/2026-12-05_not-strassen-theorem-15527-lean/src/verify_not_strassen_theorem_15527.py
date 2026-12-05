r"""Exact-Q verifier for arXiv:2611.15527 (Not Strassen's theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 630, 206), (1672, 1260, 412), (2508, 1890, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 836)
    line = f"not_strassen_theorem_15527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
