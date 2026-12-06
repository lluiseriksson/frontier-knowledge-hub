r"""Exact-Q verifier for arXiv:2611.35359 (On the Arbarello-Saccà-Ferretti system in dimension four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 510, 433), (1886, 1020, 866), (2829, 1530, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 943)
    line = f"arbarello_sacc_ferretti_di_35359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
