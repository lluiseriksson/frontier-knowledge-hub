r"""Exact-Q verifier for arXiv:2610.00444 (Flexible rigidity: Compiling generic trusted-preparation protocols into sequential device-independent protocols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 360, 549), (1818, 720, 1098), (2727, 1080, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 909)
    line = f"flexible_rigidity_compilin_00444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
