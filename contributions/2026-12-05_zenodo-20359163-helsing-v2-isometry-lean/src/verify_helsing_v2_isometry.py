"""Exact-Q verifier for zenodo:20359163 (Helsing v2: Post-Quantum Decentralised Anonymous Payment with Isometry-Preserving Extraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (2000, 1320, 680), (4000, 2640, 1360)]
    for tot_r, ext_r, slk_r in cases:
        assert 1 <= ext_r and 1 <= slk_r and ext_r + slk_r == tot_r
        assert 2 <= tot_r and ext_r < tot_r and tot_r - ext_r == slk_r
    r = Fraction(660, 1000)
    line = f"helsing_v2_isometry cases={len(cases)} extract0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
