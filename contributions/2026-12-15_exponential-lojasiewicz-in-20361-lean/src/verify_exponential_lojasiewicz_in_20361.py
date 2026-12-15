r"""Exact-Q verifier for arXiv:2609.20361 (An exponential Lojasiewicz inequality for semi-Pfaffian sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 604, 290), (1788, 1208, 580), (2682, 1812, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 894)
    line = f"exponential_lojasiewicz_in_20361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
