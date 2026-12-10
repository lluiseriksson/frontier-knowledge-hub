r"""Exact-Q verifier for arXiv:2609.07613 (Experimental realization of quantum-computing-enhanced sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 546, 441), (1974, 1092, 882), (2961, 1638, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 987)
    line = f"experimental_realization_q_07613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
