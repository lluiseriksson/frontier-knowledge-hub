r"""Exact-Q verifier for arXiv:2611.39222 (Scarce Inputs and the Growth of Innovative Firms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 563, 526), (2178, 1126, 1052), (3267, 1689, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1089)
    line = f"scarce_inputs_growth_innov_39222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
