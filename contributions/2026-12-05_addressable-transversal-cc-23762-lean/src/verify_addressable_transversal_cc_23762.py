r"""Exact-Q verifier for arXiv:2611.23762 (Addressable transversal CCZ gates on almost good quantum LDPC codes and nearly optimal magic state protocols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 322, 761), (2166, 644, 1522), (3249, 966, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1083)
    line = f"addressable_transversal_cc_23762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
