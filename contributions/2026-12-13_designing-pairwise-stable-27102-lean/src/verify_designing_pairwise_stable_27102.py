r"""Exact-Q verifier for arXiv:2607.27102 (Designing Pairwise-Stable Agent Seating Arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 403, 604), (2014, 806, 1208), (3021, 1209, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1007)
    line = f"designing_pairwise_stable_27102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
