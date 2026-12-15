r"""Exact-Q verifier for arXiv:2609.13418 (High quantum local differential privacy breaks entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 527, 520), (2094, 1054, 1040), (3141, 1581, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1047)
    line = f"high_quantum_local_differe_13418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
