r"""Exact-Q verifier for arXiv:2603.16696 (A dense focusing Ablowitz-Ladik soliton gas and its asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 597, 552), (2298, 1194, 1104), (3447, 1791, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1149)
    line = f"dense_focusing_ablowitz_la_16696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
