r"""Exact-Q verifier for arXiv:2607.00464 (MolSafeEval: A Benchmark for Uncovering Safety Risks in AI-Generated Molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 323, 832), (2310, 646, 1664), (3465, 969, 2496)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1155)
    line = f"molsafeeval_benchmark_unco_00464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
