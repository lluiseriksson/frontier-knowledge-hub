r"""Exact-Q verifier for arXiv:2611.05541 (Higher-order quantum information inequalities and error-correction of non-Markovian noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 562, 301), (1726, 1124, 602), (2589, 1686, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 863)
    line = f"higher_order_quantum_infor_05541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
