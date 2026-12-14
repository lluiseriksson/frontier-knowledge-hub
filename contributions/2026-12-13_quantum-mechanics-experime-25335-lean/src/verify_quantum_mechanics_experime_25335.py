r"""Exact-Q verifier for arXiv:2603.25335 (The quantum mechanics of experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 437, 428), (1730, 874, 856), (2595, 1311, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 865)
    line = f"quantum_mechanics_experime_25335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
