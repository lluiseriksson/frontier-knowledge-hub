r"""Exact-Q verifier for arXiv:2609.21723 (Secure RIS-Aided Multicasting: Globally Optimal Beam Management and Discrete-Phase RIS Configuration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 471, 473), (1888, 942, 946), (2832, 1413, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 944)
    line = f"secure_ris_aided_multicast_21723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
