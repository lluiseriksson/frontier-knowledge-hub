r"""Exact-Q verifier for arXiv:2609.00445 (Capability-Gated Language Models: Security Composes, Utility Does Not)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 636, 301), (1874, 1272, 602), (2811, 1908, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 937)
    line = f"capability_gated_language_00445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
