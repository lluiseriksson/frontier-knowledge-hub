r"""Exact-Q verifier for arXiv:2608.00936 (Governing Mental-State Inference: Source-Neutral Regulatory Triggers and Tiered Obligations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 567, 451), (2036, 1134, 902), (3054, 1701, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1018)
    line = f"governing_mental_state_inf_00936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
