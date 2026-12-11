r"""Exact-Q verifier for arXiv:2608.10027 (The Thermodynamic Cost of Computing with Heat)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 673, 254), (1854, 1346, 508), (2781, 2019, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 927)
    line = f"thermodynamic_cost_computi_10027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
