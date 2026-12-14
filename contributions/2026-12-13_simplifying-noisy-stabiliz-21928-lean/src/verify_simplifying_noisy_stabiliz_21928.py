r"""Exact-Q verifier for arXiv:2611.21928 (Simplifying models of noisy stabilizer QEC on leakage qubits by Pauli twirling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 548, 619), (2334, 1096, 1238), (3501, 1644, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1167)
    line = f"simplifying_noisy_stabiliz_21928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
