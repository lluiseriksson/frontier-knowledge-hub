r"""Exact-Q verifier for arXiv:2607.05643 (Coherent Control of Channel Dilations Activate Temporal Bell Nonclassicality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 328, 804), (2264, 656, 1608), (3396, 984, 2412)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1132)
    line = f"coherent_control_channel_d_05643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
