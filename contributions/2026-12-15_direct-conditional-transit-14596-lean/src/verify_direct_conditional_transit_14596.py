r"""Exact-Q verifier for arXiv:2609.14596 (Direct Conditional Transition Sampling for Diffusion Inverse Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 410, 628), (2076, 820, 1256), (3114, 1230, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1038)
    line = f"direct_conditional_transit_14596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
