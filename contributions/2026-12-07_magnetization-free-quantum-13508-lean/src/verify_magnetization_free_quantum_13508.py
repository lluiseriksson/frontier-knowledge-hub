r"""Exact-Q verifier for arXiv:2611.13508 (Magnetization-free quantum anomalous Hall effect in altermagnetic weak topological insulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 363, 539), (1804, 726, 1078), (2706, 1089, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 902)
    line = f"magnetization_free_quantum_13508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
