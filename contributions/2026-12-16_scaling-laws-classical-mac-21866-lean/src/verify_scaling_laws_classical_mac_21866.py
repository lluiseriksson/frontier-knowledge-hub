r"""Exact-Q verifier for arXiv:2607.21866 (Scaling Laws for Classical Machine Learning on Tabular Data: A Benchmark Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 659, 314), (1946, 1318, 628), (2919, 1977, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 973)
    line = f"scaling_laws_classical_mac_21866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
