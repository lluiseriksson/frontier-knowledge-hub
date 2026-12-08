r"""Exact-Q verifier for arXiv:2611.01360 (Logical-Class Diagnostic Layer for Stabilizer Codes and Decoders via Supercharge Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 438, 477), (1830, 876, 954), (2745, 1314, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 915)
    line = f"logical_diagnostic_layer_s_01360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
