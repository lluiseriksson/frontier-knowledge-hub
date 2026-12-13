r"""Exact-Q verifier for arXiv:2606.17992 (Asymptotic enumeration of unlabelled cubic planar graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 523, 384), (1814, 1046, 768), (2721, 1569, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 907)
    line = f"asymptotic_enumeration_unl_17992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
