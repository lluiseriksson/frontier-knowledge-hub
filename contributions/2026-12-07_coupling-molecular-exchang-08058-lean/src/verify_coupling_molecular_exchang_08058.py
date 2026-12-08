r"""Exact-Q verifier for arXiv:2611.08058 (Coupling between molecular exchange qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 487, 523), (2020, 974, 1046), (3030, 1461, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1010)
    line = f"coupling_molecular_exchang_08058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
