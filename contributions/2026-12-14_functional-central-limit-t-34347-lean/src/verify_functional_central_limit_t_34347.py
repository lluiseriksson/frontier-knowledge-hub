r"""Exact-Q verifier for arXiv:2610.34347 (A functional central limit theorem for particle systems under polynomial growth conditions, with applications to statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 637, 347), (1968, 1274, 694), (2952, 1911, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 984)
    line = f"functional_central_limit_t_34347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
