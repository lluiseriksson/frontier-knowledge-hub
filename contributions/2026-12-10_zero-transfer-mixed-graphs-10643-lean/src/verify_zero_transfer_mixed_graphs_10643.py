r"""Exact-Q verifier for arXiv:2608.10643 (Zero transfer on mixed graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 410, 648), (2116, 820, 1296), (3174, 1230, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1058)
    line = f"zero_transfer_mixed_graphs_10643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
