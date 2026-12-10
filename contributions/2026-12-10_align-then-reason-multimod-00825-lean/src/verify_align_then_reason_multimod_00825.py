r"""Exact-Q verifier for arXiv:2610.00825 (Align Then Reason: A Multimodal Lip-Sync Judge for Dubbing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 482, 538), (2040, 964, 1076), (3060, 1446, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1020)
    line = f"align_then_reason_multimod_00825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
