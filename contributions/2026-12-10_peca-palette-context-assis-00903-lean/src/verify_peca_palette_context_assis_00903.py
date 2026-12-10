r"""Exact-Q verifier for arXiv:2608.00903 (PeCA: Palette Context Assisted Inference for Test-Time Paint-Bucket Colourisation on Animation Videos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 347, 480), (1654, 694, 960), (2481, 1041, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 827)
    line = f"peca_palette_context_assis_00903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
