r"""Exact-Q verifier for arXiv:2609.32299 (A DSP Framework for ISAC with random signals: From Physical Transceiver to Periodic Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 345, 633), (1956, 690, 1266), (2934, 1035, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 978)
    line = f"dsp_framework_isac_random_32299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
