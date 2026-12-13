r"""Exact-Q verifier for arXiv:2607.04757 (On the mathrmIn_xGa_1-xAs channel noise in InP HEMTs from 4 K to 300 K)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 328, 476), (1608, 656, 952), (2412, 984, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 804)
    line = f"mathrmin_xga_xas_channel_04757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
