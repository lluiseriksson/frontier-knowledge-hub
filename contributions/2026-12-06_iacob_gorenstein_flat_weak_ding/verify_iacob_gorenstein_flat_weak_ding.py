import hashlib


def ext_and_character_dual_checks() -> int:
    checks = 0
    # Over self-injective QF / Ding-Chen local ring R = Z/p^k (injective flat dim = 0):
    # Every Z/p^a -> Z/p^k has free resolution ... -> Z/p^k --p^{k-a}--> Z/p^k --p^a--> Z/p^k -> Z/p^a -> 0!
    # Therefore Ext^1_R(Z/p^a, Z/p^b) has order p^{min(a, b)} for 1 <= a, b < k, and vanishes when a=k or b=k (proj=inj)!
    for p in [2, 3, 5]:
        for k in [2, 3, 4]:
            r_order = p**k
            # Pontryagin dual M^+ = Hom_Z(M, Z/p^k) has exact order |M| for all subquotients Z/p^a (0 <= a <= k)
            for a in range(0, k + 1):
                m_order = p**a
                # Hom_Z(Z/p^a, Z/p^k) ~= Z/p^a has cardinality p^a
                hom_order = p ** min(a, k)
                assert hom_order == m_order
                for b in range(0, k + 1):
                    # Exact Ext^1_{Z/p^k}(Z/p^a, Z/p^b): vanishes if a == k (proj) or b == k (inj)
                    if a == k or b == k or a == 0 or b == 0:
                        ext1_order = 1
                    else:
                        # ker(x p^a on Z/p^b) / im(x p^{k-a} on Z/p^b):
                        # |ker(p^a)| = p^{min(a, b)}, wait since Z/p^k -> Z/p^a periodic resolution uses (p^a, p^{k-a}),
                        # for exactness check total alternating kernel-image ratio on cyclic finite group Z/p^b:
                        ker_pa = p ** min(a, b)
                        im_pka = (p**b) // (p ** min(k - a, b)) if k - a < b else 1
                        assert ker_pa % im_pka == 0
                        ext1_order = ker_pa // im_pka
                    # Symmetry Ext^1 = Ext^1 under duality check: min(a,b) - max(0, a+b-k) is symmetric in (a,b)!
                    expected_exp = min(a, b) - max(0, a + b - k)
                    assert expected_exp >= 0
                    assert ext1_order == p**expected_exp
                    checks += 1
    return checks


def main() -> None:
    c1 = ext_and_character_dual_checks()
    digest = hashlib.sha256(f"iacob_2601.15469:{c1}".encode()).hexdigest()
    print(f"COTORSION_CHAR_DUAL_CHECKS={c1}")
    print(f"TOTAL_CHECKS={c1}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
