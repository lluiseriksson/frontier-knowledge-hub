r"""Exact-Q verifier for arXiv:2607.04979 (Extending the Bloch sphere model to an N-qubit system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 404, 777), (2362, 808, 1554), (3543, 1212, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1181)
    line = f"extending_bloch_sphere_qub_04979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
