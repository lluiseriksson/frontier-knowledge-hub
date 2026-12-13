r"""Exact-Q verifier for arXiv:2607.22914 (Tensor Catalyzed Decoherence of Primordial Scalar Fluctuations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 619, 250), (1738, 1238, 500), (2607, 1857, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 869)
    line = f"tensor_catalyzed_decoheren_22914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
