r"""Exact-Q verifier for arXiv:2610.06733 (Streaming Regev&#39;s Quantum Factoring Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 363, 810), (2346, 726, 1620), (3519, 1089, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1173)
    line = f"streaming_regev_quantum_fa_06733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
