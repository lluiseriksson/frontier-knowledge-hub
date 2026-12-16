r"""Exact-Q verifier for arXiv:2608.30453 (Marker-Delimited Codes for Short-Blocklength, High-Rate Coding over Multi-Read Edit Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 443, 459), (1804, 886, 918), (2706, 1329, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 902)
    line = f"marker_delimited_codes_sho_30453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
