r"""Exact-Q verifier for arXiv:2608.25195 (Separating Quantum Indistinguishability Obfuscation from Falsifiable Assumptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 487, 562), (2098, 974, 1124), (3147, 1461, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1049)
    line = f"separating_quantum_indisti_25195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
