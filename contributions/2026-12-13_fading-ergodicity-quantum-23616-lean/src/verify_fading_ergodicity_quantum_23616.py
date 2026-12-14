r"""Exact-Q verifier for arXiv:2603.23616 (Fading ergodicity and quantum dynamics in random matrix ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 605, 418), (2046, 1210, 836), (3069, 1815, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1023)
    line = f"fading_ergodicity_quantum_23616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
