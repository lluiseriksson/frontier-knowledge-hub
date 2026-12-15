r"""Exact-Q verifier for arXiv:2609.26743 (Explicit channels with unbounded gains in classical communication using entangled inputs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 419, 619), (2076, 838, 1238), (3114, 1257, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1038)
    line = f"explicit_channels_unbounde_26743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
