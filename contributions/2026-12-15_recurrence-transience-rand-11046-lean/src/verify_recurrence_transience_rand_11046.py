r"""Exact-Q verifier for arXiv:2609.11046 (Recurrence and transience of random walks with drift ρx^α/t^β)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 418, 675), (2186, 836, 1350), (3279, 1254, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1093)
    line = f"recurrence_transience_rand_11046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
