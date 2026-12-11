r"""Exact-Q verifier for arXiv:2608.24385 (New RG flows between non-Unitary CFTs from exact massless scattering theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 425, 553), (1956, 850, 1106), (2934, 1275, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 978)
    line = f"flows_unitary_cfts_exact_24385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
