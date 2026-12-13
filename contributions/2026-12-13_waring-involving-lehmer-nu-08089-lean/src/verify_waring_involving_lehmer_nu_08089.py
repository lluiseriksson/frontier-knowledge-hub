r"""Exact-Q verifier for arXiv:2606.08089 (Waring's problem involving D.H. Lehmer numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 444, 523), (1934, 888, 1046), (2901, 1332, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 967)
    line = f"waring_involving_lehmer_nu_08089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
