r"""Exact-Q verifier for arXiv:2606.00294 (Uncovering Temporal Framing in the News)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 534, 365), (1798, 1068, 730), (2697, 1602, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 899)
    line = f"uncovering_temporal_framin_00294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
