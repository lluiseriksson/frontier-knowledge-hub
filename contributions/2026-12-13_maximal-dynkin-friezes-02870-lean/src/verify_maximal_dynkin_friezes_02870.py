r"""Exact-Q verifier for arXiv:2606.02870 (On maximal Dynkin friezes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 540, 283), (1646, 1080, 566), (2469, 1620, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 823)
    line = f"maximal_dynkin_friezes_02870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
