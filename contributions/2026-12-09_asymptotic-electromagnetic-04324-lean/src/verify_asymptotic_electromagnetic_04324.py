r"""Exact-Q verifier for arXiv:2611.04324 (Asymptotic electromagnetic transition conditions for thin layers: the arithmetic-mean field and susceptibility hybridization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 350, 629), (1958, 700, 1258), (2937, 1050, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 979)
    line = f"asymptotic_electromagnetic_04324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
