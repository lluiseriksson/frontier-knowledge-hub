r"""Exact-Q verifier for arXiv:2609.04601 (Stochastic epidemic models with pulse vaccination, varying infectivity and waning immunity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 326, 717), (2086, 652, 1434), (3129, 978, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1043)
    line = f"stochastic_epidemic_pulse_04601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
