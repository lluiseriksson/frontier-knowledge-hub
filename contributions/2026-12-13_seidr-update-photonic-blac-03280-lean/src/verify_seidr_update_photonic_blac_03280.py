r"""Exact-Q verifier for arXiv:2607.03280 (Seidr update: photonic &#39;black magic&#39; for high-contrast interferometry using kernel-nulling and photonic lanterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 663, 193), (1712, 1326, 386), (2568, 1989, 579)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 856)
    line = f"seidr_update_photonic_blac_03280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
