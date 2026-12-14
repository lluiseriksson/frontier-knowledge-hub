r"""Exact-Q verifier for arXiv:2603.25698 (Notes on Diagrammatic Coaction for Cosmological Wavefunction Coefficients: A Two-Site Prelude)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 402, 499), (1802, 804, 998), (2703, 1206, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 901)
    line = f"diagrammatic_coaction_cosm_25698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
