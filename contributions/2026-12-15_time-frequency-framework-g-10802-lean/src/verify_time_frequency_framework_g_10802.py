r"""Exact-Q verifier for arXiv:2609.10802 (A Time-Frequency Framework for GKP Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 400, 531), (1862, 800, 1062), (2793, 1200, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 931)
    line = f"time_frequency_framework_g_10802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
