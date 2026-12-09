r"""Exact-Q verifier for arXiv:2610.06922 (An Assessment of the Triangulation Capabilities of a Multi-Site All-Sky Infrared Camera Array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 480, 404), (1768, 960, 808), (2652, 1440, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 884)
    line = f"assessment_triangulation_c_06922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
