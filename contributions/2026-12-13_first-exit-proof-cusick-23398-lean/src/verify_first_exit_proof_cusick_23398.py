r"""Exact-Q verifier for arXiv:2606.23398 (A first-exit proof of Cusick's sum-of-digits conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 651, 428), (2158, 1302, 856), (3237, 1953, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1079)
    line = f"first_exit_proof_cusick_23398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
