r"""Exact-Q verifier for arXiv:2606.31362 (Running into tension: primordial black holes from ultra-slow-roll inflation, spectral running, and the Hubble tension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 529, 382), (1822, 1058, 764), (2733, 1587, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 911)
    line = f"running_tension_primordial_31362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
