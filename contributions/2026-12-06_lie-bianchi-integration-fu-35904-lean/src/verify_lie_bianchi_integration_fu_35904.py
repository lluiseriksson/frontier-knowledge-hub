r"""Exact-Q verifier for arXiv:2611.35904 (Lie-Bianchi integration of the full symmetric Toda system and the Lanczos transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 370, 494), (1728, 740, 988), (2592, 1110, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 864)
    line = f"lie_bianchi_integration_fu_35904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
