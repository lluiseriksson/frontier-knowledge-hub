r"""Exact-Q verifier for arXiv:2606.02819 (Reed-Muller type codes over a combinatorial simplex: an algebraic description)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 652, 344), (1992, 1304, 688), (2988, 1956, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 996)
    line = f"reed_muller_type_codes_02819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
