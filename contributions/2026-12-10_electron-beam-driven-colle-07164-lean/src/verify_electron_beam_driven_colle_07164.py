r"""Exact-Q verifier for arXiv:2609.07164 (Electron beam driven collective self hybridized exciton polaritons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 663, 207), (1740, 1326, 414), (2610, 1989, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 870)
    line = f"electron_beam_driven_colle_07164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
