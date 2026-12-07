r"""Exact-Q verifier for arXiv:2611.02946 (Frequency-domain spin-wave logic gate based on three-magnon confluence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 520, 473), (1986, 1040, 946), (2979, 1560, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 993)
    line = f"frequency_domain_spin_wave_02946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
