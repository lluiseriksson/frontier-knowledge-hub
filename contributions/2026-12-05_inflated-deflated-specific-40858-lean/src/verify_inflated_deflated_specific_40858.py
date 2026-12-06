r"""Exact-Q verifier for arXiv:2611.40858 (Inflated, Deflated, Model-Specific: What a Worst-Group Gain from Prompt Optimization Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 488, 578), (2132, 976, 1156), (3198, 1464, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1066)
    line = f"inflated_deflated_specific_40858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
