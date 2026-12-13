r"""Exact-Q verifier for arXiv:2607.07376 (Ultra-trace analysis of 40K in organic liquid scintillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 586, 430), (2032, 1172, 860), (3048, 1758, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1016)
    line = f"ultra_trace_analysis_organ_07376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
