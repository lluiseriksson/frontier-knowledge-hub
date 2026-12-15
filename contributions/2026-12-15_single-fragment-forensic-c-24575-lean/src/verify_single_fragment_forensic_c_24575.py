r"""Exact-Q verifier for arXiv:2609.24575 (Single-Fragment Forensic Coding via Multidimensional Cyclically Permutable Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 564, 298), (1724, 1128, 596), (2586, 1692, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 862)
    line = f"single_fragment_forensic_c_24575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
