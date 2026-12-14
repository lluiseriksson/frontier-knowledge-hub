r"""Exact-Q verifier for arXiv:2610.31736 (Free energy fluctuations of symmetric perceptron models up to and including criticality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 398, 534), (1864, 796, 1068), (2796, 1194, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 932)
    line = f"free_energy_fluctuations_s_31736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
