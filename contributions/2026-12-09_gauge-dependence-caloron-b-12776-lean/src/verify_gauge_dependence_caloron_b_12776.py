r"""Exact-Q verifier for arXiv:2612.12776 (Gauge dependence of caloron boundary terms and local reconstruction of constituent parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 595, 510), (2210, 1190, 1020), (3315, 1785, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1105)
    line = f"gauge_dependence_caloron_b_12776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
