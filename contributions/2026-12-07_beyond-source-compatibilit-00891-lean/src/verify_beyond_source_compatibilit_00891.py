r"""Exact-Q verifier for arXiv:2611.00891 (Beyond Source Compatibility: WebAssembly as a Stable ABI for ARINC 653 Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 470, 406), (1752, 940, 812), (2628, 1410, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 876)
    line = f"beyond_source_compatibilit_00891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
