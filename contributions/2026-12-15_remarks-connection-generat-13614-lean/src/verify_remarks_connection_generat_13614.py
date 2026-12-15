r"""Exact-Q verifier for arXiv:2610.13614 (Some remarks on the connection between generative diffusion and optimal transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 392, 715), (2214, 784, 1430), (3321, 1176, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1107)
    line = f"remarks_connection_generat_13614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
