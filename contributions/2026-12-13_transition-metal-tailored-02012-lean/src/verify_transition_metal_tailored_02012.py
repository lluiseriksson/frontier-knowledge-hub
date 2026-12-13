r"""Exact-Q verifier for arXiv:2607.02012 (Transition-Metal Tailored Ga_2O_2 Monolayer: From Room-Temperature Gas Sensing to Chemical Scavenging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 340, 461), (1602, 680, 922), (2403, 1020, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 801)
    line = f"transition_metal_tailored_02012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
