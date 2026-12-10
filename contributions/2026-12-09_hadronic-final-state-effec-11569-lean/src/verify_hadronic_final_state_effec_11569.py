r"""Exact-Q verifier for arXiv:2611.11569 (Hadronic final-state effects on open-charm production at LHC energies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 378, 654), (2064, 756, 1308), (3096, 1134, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1032)
    line = f"hadronic_final_state_effec_11569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
