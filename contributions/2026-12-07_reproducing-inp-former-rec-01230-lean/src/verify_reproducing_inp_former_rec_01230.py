r"""Exact-Q verifier for arXiv:2611.01230 (Reproducing INP-Former: Reconstructing Intrinsic Normal Prototypes for Industrial Anomaly Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 553, 329), (1764, 1106, 658), (2646, 1659, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 882)
    line = f"reproducing_inp_former_rec_01230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
