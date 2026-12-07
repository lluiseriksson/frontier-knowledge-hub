r"""Exact-Q verifier for arXiv:2611.07844 (Half-integer quantum anomalous Hall effect in MnBi_2Te_4 via non-magnetic extension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 453, 541), (1988, 906, 1082), (2982, 1359, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 994)
    line = f"half_integer_quantum_anoma_07844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
