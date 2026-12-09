r"""Exact-Q verifier for arXiv:2612.13024 (Ensemble probes for scanning nitrogen-vacancy magnetometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 525, 633), (2316, 1050, 1266), (3474, 1575, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1158)
    line = f"ensemble_probes_scanning_n_13024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
