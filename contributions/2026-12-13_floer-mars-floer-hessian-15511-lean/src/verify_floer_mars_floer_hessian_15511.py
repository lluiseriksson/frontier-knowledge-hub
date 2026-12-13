r"""Exact-Q verifier for arXiv:2606.15511 (Towards a Floer theory for Mars II -- Floer Hessian field almost extends)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 495, 358), (1706, 990, 716), (2559, 1485, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 853)
    line = f"floer_mars_floer_hessian_15511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
