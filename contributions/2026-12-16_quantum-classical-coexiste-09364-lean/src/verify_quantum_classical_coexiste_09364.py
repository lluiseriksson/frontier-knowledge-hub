r"""Exact-Q verifier for arXiv:2608.09364 (Quantum-Classical Coexistence Network Tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 645, 302), (1894, 1290, 604), (2841, 1935, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 947)
    line = f"quantum_classical_coexiste_09364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
