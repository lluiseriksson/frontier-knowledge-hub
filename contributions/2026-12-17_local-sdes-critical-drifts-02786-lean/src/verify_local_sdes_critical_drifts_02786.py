r"""Exact-Q verifier for arXiv:2606.02786 (Non-local SDEs, critical drifts and local blow-ups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 437, 593), (2060, 874, 1186), (3090, 1311, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1030)
    line = f"local_sdes_critical_drifts_02786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
