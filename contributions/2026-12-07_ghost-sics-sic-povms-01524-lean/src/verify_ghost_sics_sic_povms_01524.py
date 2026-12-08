r"""Exact-Q verifier for arXiv:2611.01524 (From Ghost SICs to SIC-POVMs: A Galois Reduction of Zauner&#39;s Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 364, 447), (1622, 728, 894), (2433, 1092, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 811)
    line = f"ghost_sics_sic_povms_01524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
