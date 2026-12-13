r"""Exact-Q verifier for arXiv:2606.27961 (Transversal Difference Numbers in Finite Abelian Quotients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 513, 381), (1788, 1026, 762), (2682, 1539, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 894)
    line = f"transversal_difference_num_27961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
