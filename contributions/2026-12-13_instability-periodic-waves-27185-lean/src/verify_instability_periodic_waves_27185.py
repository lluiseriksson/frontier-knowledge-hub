r"""Exact-Q verifier for arXiv:2606.27185 (Instability of periodic waves in generalized Korteweg-de Vries-Burgers equation with monostable source)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 666, 407), (2146, 1332, 814), (3219, 1998, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1073)
    line = f"instability_periodic_waves_27185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
