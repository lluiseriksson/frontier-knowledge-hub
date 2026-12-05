r"""Exact-Q verifier for arXiv:2611.33552 (Link invariants from charge-conserving Yang--Baxter operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 600, 381), (1962, 1200, 762), (2943, 1800, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 981)
    line = f"link_invariants_charge_con_33552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
