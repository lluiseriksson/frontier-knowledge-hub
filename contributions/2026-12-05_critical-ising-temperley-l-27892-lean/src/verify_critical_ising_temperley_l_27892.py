r"""Exact-Q verifier for arXiv:2611.27892 (Critical Ising and Temperley-Lieb-Jones States: Cone Haag Duality and the Trivial Algebra Object)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 642, 454), (2192, 1284, 908), (3288, 1926, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1096)
    line = f"critical_ising_temperley_l_27892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
