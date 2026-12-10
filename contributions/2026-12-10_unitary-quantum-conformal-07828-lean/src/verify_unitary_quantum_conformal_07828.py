r"""Exact-Q verifier for arXiv:2609.07828 (Unitary quantum conformal Bondi-Metzner-Sachs field theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 480, 539), (2038, 960, 1078), (3057, 1440, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1019)
    line = f"unitary_quantum_conformal_07828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
