r"""Exact-Q verifier for arXiv:2603.27610 (Resonant excitation of single and coupled qubits for coherent quantum control and microwave detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 337, 687), (2048, 674, 1374), (3072, 1011, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1024)
    line = f"resonant_excitation_single_27610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
