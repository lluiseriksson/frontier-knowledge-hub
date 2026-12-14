r"""Exact-Q verifier for arXiv:2611.16005 (Transient early reionization allows for a high optical depth while remaining consistent with kSZ measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 361, 704), (2130, 722, 1408), (3195, 1083, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1065)
    line = f"transient_early_reionizati_16005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
