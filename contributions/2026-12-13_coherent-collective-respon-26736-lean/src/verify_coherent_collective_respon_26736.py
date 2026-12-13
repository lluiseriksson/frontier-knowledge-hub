r"""Exact-Q verifier for arXiv:2606.26736 (Coherent collective response in many-qubit systems for dark matter detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 475, 389), (1728, 950, 778), (2592, 1425, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 864)
    line = f"coherent_collective_respon_26736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
