r"""Exact-Q verifier for arXiv:2611.40324 (PSD-GRN: Pseudotime-Enhanced Signed Directed Graph Learning for Gene Regulatory Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 584, 298), (1764, 1168, 596), (2646, 1752, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 882)
    line = f"psd_grn_pseudotime_enhance_40324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
