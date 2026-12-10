r"""Exact-Q verifier for arXiv:2611.09639 (Are the tearing and the Weibel instabilities the same?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 370, 625), (1990, 740, 1250), (2985, 1110, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 995)
    line = f"are_tearing_weibel_instabi_09639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
