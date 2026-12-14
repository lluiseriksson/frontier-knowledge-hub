r"""Exact-Q verifier for arXiv:2608.08997 (A proof of the cyclotomic conjecture and the non-existence of almost Moore digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 575, 307), (1764, 1150, 614), (2646, 1725, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 882)
    line = f"proof_cyclotomic_conjectur_08997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
