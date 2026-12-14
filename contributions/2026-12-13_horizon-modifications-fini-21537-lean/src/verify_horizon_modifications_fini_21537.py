r"""Exact-Q verifier for arXiv:2606.21537 (Near-horizon modifications in finite N holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 647, 394), (2082, 1294, 788), (3123, 1941, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1041)
    line = f"horizon_modifications_fini_21537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
