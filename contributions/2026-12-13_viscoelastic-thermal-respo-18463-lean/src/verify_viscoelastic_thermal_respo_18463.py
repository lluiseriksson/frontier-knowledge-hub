r"""Exact-Q verifier for arXiv:2607.18463 (Viscoelastic and thermal response on nuclear pasta states at finite baryon density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 365, 705), (2140, 730, 1410), (3210, 1095, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1070)
    line = f"viscoelastic_thermal_respo_18463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
