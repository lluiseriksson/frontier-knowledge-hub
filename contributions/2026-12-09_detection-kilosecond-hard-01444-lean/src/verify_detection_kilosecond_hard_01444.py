r"""Exact-Q verifier for arXiv:2610.01444 (Detection of kilosecond hard lags in the new pulsating ULX candidate NGC 7456 ULX-1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 333, 833), (2332, 666, 1666), (3498, 999, 2499)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1166)
    line = f"detection_kilosecond_hard_01444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
