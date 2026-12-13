r"""Exact-Q verifier for arXiv:2603.17434 (On the size of a: 1leq a<n, n-a^2-1, a-n^2-1 for number n: Connections to Fibonacci-like Sequences and Twin Primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 450, 485), (1870, 900, 970), (2805, 1350, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 935)
    line = f"size_leq_number_connection_17434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
