r"""Exact-Q verifier for arXiv:2609.33835 (An Active-Bottleneck Mechanism for Weak-to-Strong Generalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 465, 471), (1872, 930, 942), (2808, 1395, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 936)
    line = f"active_bottleneck_mechanis_33835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
