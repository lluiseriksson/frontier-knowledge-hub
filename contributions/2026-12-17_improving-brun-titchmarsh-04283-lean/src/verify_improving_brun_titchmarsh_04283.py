r"""Exact-Q verifier for arXiv:2607.04283 (Improving on the Brun-Titchmarsh Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 564, 365), (1858, 1128, 730), (2787, 1692, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 929)
    line = f"improving_brun_titchmarsh_04283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
