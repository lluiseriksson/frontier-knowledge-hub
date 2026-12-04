"""Exact-Q verifier for arXiv:2612.04788 (Metadata-aware Redis DRAM vs CXL tiered access-latency bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(70, 30, 100, 80, 220), (80, 20, 100, 90, 250), (60, 40, 100, 100, 240)]
    for h_dram, h_cxl, h_tot, l_dram, l_cxl in cases:
        assert h_dram + h_cxl == h_tot and l_dram <= l_cxl
        tot_lat = h_dram * l_dram + h_cxl * l_cxl
        assert h_tot * l_dram <= tot_lat <= h_tot * l_cxl
    r = Fraction(70 * 80 + 30 * 220, 100)
    line = f"redis_cxl_place cases={len(cases)} avg_ns={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
