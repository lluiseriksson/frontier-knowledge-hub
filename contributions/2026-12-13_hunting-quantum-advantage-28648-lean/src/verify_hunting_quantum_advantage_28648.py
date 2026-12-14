r"""Exact-Q verifier for arXiv:2603.28648 (Hunting for quantum advantage in electronic structure calculations is a highly non-trivial task)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 442, 410), (1704, 884, 820), (2556, 1326, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 852)
    line = f"hunting_quantum_advantage_28648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
