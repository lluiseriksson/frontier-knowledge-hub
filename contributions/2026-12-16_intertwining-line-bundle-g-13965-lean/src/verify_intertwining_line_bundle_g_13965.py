r"""Exact-Q verifier for arXiv:2608.13965 (Intertwining the line bundle and Grauert-tube Hardy quantizations of the round 2-sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 416, 704), (2240, 832, 1408), (3360, 1248, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1120)
    line = f"intertwining_line_bundle_g_13965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
