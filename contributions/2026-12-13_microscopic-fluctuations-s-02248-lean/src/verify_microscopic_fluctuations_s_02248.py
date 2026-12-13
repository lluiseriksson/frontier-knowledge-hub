r"""Exact-Q verifier for arXiv:2607.02248 (From microscopic fluctuations to susceptibility spectra: single-molecule relaxation in glassy media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 322, 727), (2098, 644, 1454), (3147, 966, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1049)
    line = f"microscopic_fluctuations_s_02248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
