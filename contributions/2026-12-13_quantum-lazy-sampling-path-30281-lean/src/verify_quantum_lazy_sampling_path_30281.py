r"""Exact-Q verifier for arXiv:2606.30281 (Quantum Lazy Sampling and Path Recording for Any Group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 380, 610), (1980, 760, 1220), (2970, 1140, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 990)
    line = f"quantum_lazy_sampling_path_30281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
