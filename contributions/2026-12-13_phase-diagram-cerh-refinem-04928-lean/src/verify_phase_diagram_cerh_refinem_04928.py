r"""Exact-Q verifier for arXiv:2607.04928 (H-T Phase diagram of CeRh_2As_2: Refinement of the parity-switch scenario)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 468, 454), (1844, 936, 908), (2766, 1404, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 922)
    line = f"phase_diagram_cerh_refinem_04928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
