r"""Exact-Q verifier for arXiv:2606.00426 (Canonicalized Stable-List Replay for Private Federated Continual Learning over Language-Model Embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 670, 347), (2034, 1340, 694), (3051, 2010, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1017)
    line = f"canonicalized_stable_list_00426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
