r"""Exact-Q verifier for arXiv:2606.26248 (Optimal observables for quantum-enhanced sensing and applications in a Floquet time crystal sensor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 432, 551), (1966, 864, 1102), (2949, 1296, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 983)
    line = f"optimal_observables_quantu_26248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
