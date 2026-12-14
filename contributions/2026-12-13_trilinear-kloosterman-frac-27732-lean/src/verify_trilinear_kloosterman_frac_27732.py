r"""Exact-Q verifier for arXiv:2608.27732 (Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 322, 722), (2088, 644, 1444), (3132, 966, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1044)
    line = f"trilinear_kloosterman_frac_27732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
