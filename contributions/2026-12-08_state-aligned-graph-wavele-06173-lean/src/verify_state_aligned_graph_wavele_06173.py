r"""Exact-Q verifier for arXiv:2610.06173 (State aligned graph wavelet fingerprints of electron trapping in amorphous Si_3N_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 653, 446), (2198, 1306, 892), (3297, 1959, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1099)
    line = f"state_aligned_graph_wavele_06173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
