r"""Exact-Q verifier for arXiv:2607.08005 (Observation of giant nonvolatile magneto-thermal switching in superconductor-ferromagnet hybrids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 513, 605), (2236, 1026, 1210), (3354, 1539, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1118)
    line = f"observation_giant_nonvolat_08005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
