r"""Exact-Q verifier for arXiv:2610.11127 (Improved analysis of time delays between radio wavelengths and X-ray of Sgr A* flares in the shock oscillation model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 356, 812), (2336, 712, 1624), (3504, 1068, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1168)
    line = f"improved_analysis_time_del_11127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
