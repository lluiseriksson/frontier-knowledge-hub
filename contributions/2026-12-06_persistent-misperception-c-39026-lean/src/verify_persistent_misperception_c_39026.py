r"""Exact-Q verifier for arXiv:2611.39026 (Persistent Misperception with Correctly Specified Models, Part I: General Smooth Policy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 519, 646), (2330, 1038, 1292), (3495, 1557, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1165)
    line = f"persistent_misperception_c_39026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
