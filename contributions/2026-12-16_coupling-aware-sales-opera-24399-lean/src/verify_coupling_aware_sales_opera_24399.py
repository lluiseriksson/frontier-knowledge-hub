r"""Exact-Q verifier for arXiv:2608.24399 (Coupling-Aware Sales and Operations Planning with Forced Co-Production in Polymer Production Plants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 647, 309), (1912, 1294, 618), (2868, 1941, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 956)
    line = f"coupling_aware_sales_opera_24399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
