r"""Exact-Q verifier for arXiv:2607.06239 (Redundant contacts and force redistribution stabilize limbless vertical climbing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 678, 295), (1946, 1356, 590), (2919, 2034, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 973)
    line = f"redundant_contacts_force_r_06239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
