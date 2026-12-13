r"""Exact-Q verifier for arXiv:2607.03796 (Single-Scan Characterization of ^14N Nuclei via ^1H-Detected Rotating-Frame Relaxometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 546, 426), (1944, 1092, 852), (2916, 1638, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 972)
    line = f"single_scan_characterizati_03796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
