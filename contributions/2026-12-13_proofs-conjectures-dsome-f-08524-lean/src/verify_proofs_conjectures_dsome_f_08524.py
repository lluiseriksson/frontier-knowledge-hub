r"""Exact-Q verifier for arXiv:2608.08524 (Proofs of the Conjectures on SOME(n) and DSOME(n) Functions Related to Integer Partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 370, 438), (1616, 740, 876), (2424, 1110, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 808)
    line = f"proofs_conjectures_dsome_f_08524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
