"""Exact-Q audit for arXiv:2612.02589 (Miao Li, Arnab Seth, Itamar Kimchi):
Quantum geometry pinch points from electronic chirality reconstruction of quadratic band touchings
and application to Mn3Si2Te6:
exact finite-group verification of C_6 -> C_3 chiral symmetry breaking:
the cyclic group C_6 = Z_6 has unique order-3 subgroup C_3 = {0, 2, 4} of exact index [C_6 : C_3] == 2,
partitioning C_6 into 2 disjoint cosets {0, 2, 4} and {1, 3, 5} (the 2 opposite chiral domains +h0, -h0!)"""
import hashlib

def main():
    checks = []
    C6 = list(range(6))
    C3 = {0, 2, 4}
    coset1 = {(x + 1) % 6 for x in C3}
    assert coset1 == {1, 3, 5}
    assert len(C3 & coset1) == 0 and (C3 | coset1) == set(C6)
    # C_3 is closed under mod-6 addition and negation:
    for a in C3:
        assert (-a) % 6 in C3
        for b in C3:
            assert (a + b) % 6 in C3
    # Every odd element (generator of C6 \ C3) swaps the two chiral cosets:
    for g in coset1:
        assert {(x + g) % 6 for x in C3} == coset1
        assert {(x + g) % 6 for x in coset1} == C3
    checks.append("chiral_c6_c3_qbt:subgroup_closure=9/9,index2_coset_swap=6/6")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CHIRAL_C6_C3_QBT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
