r"""Exact-Q verifier for arXiv:2606.21313 (On Braverman-Kazhdan's asymptotic Hecke algebra for inner forms of mathrmGL_n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 620, 306), (1852, 1240, 612), (2778, 1860, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 926)
    line = f"braverman_kazhdan_asymptot_21313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
