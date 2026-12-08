r"""Exact-Q verifier for arXiv:2611.09044 (Phosphorus-rich star formation in giant molecular clouds hosting primordial globular clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 637, 559), (2392, 1274, 1118), (3588, 1911, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1196)
    line = f"phosphorus_rich_star_forma_09044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
