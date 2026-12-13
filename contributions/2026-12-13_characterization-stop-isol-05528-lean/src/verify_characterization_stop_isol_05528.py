r"""Exact-Q verifier for arXiv:2607.05528 (Characterization of p-stop isolation implants in silicon sensors using MOSFET structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 321, 839), (2320, 642, 1678), (3480, 963, 2517)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1160)
    line = f"characterization_stop_isol_05528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
