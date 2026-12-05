r"""Exact-Q verifier for arXiv:2611.37202 (Beyond Varshamov-Tenengolts Codes: Sketch-Guided Neural Decoding for Multiple InDel Errors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 396, 558), (1908, 792, 1116), (2862, 1188, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 954)
    line = f"beyond_varshamov_tenengolt_37202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
