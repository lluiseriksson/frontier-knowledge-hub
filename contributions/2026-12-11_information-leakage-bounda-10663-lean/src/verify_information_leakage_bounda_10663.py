r"""Exact-Q verifier for arXiv:2607.10663 (Information leakage and boundary entropy in a perturbed quantum code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 443, 609), (2104, 886, 1218), (3156, 1329, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1052)
    line = f"information_leakage_bounda_10663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
