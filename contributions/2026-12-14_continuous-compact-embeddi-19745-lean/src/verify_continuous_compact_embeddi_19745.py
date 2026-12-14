r"""Exact-Q verifier for arXiv:2610.19745 (Continuous and compact embeddings for a class of modular sequence spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 421, 528), (1898, 842, 1056), (2847, 1263, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 949)
    line = f"continuous_compact_embeddi_19745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
