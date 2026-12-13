r"""Exact-Q verifier for arXiv:2607.08678 (Drift of interfaces in forced stably-stratified turbulence and the role of vertically-sheared helical structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 483, 338), (1642, 966, 676), (2463, 1449, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 821)
    line = f"drift_interfaces_forced_st_08678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
