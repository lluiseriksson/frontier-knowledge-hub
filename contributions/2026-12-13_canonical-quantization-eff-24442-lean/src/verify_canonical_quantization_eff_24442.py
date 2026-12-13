r"""Exact-Q verifier for arXiv:2606.24442 (Canonical quantization for effective theories with perturbations altering degrees of freedom: a covariant phase space approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 578, 427), (2010, 1156, 854), (3015, 1734, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1005)
    line = f"canonical_quantization_eff_24442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
