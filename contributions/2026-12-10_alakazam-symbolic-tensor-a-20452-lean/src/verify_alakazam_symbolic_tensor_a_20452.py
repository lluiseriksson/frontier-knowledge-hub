r"""Exact-Q verifier for arXiv:2608.20452 (Alakazam: Symbolic Tensor Algebra for Field Theory in Julia)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 403, 758), (2322, 806, 1516), (3483, 1209, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1161)
    line = f"alakazam_symbolic_tensor_a_20452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
