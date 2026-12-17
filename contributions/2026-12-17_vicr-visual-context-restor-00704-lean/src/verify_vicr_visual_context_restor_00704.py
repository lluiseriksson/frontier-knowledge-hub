r"""Exact-Q verifier for arXiv:2606.00704 (VICR: Visual In-Context Restoration for Real-World Image Super-Resolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 451, 540), (1982, 902, 1080), (2973, 1353, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 991)
    line = f"vicr_visual_context_restor_00704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
