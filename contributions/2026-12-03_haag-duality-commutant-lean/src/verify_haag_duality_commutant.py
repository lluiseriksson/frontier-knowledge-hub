"""Exact-Q audit for arXiv:2612.03617 (Liu, van Luijk, Naaijkens, Ogata, Stottmeister et al.):
Approximate Haag duality is almost exact:
exact commutant Galois connection (antitonicity, bicommutant inflation, A_3 = A_1)
on the 2-qubit Pauli group (16 operators)."""
import hashlib

def pauli1_comm(a, b):
    # 0=I, 1=X, 2=Y, 3=Z: commute iff one is I or equal
    return a == 0 or b == 0 or a == b

def pauli2_comm(p, q):
    # Commute iff number of anticommuting tensor factors is even
    anti = (0 if pauli1_comm(p[0], q[0]) else 1) + (0 if pauli1_comm(p[1], q[1]) else 1)
    return (anti % 2) == 0

def commutant(S, all_ops):
    return {x for x in all_ops if all(pauli2_comm(x, s) for s in S)}

def main():
    checks = []
    all_ops = {(a, b) for a in range(4) for b in range(4)}
    assert len(all_ops) == 16
    # Cone A = site-1 algebra {(a, 0)}; complementary cone A_c = site-2 algebra {(0, b)}
    A = {(a, 0) for a in range(4)}
    Ac = {(0, b) for b in range(4)}
    # Exact Haag duality: A' == Ac and Ac' == A and A'' == A and A_3 == A_1
    assert commutant(A, all_ops) == Ac
    assert commutant(Ac, all_ops) == A
    assert commutant(commutant(A, all_ops), all_ops) == A
    assert commutant(commutant(commutant(A, all_ops), all_ops), all_ops) == commutant(A, all_ops)
    checks.append("2qubit_pauli_haag_duality=True")

    # Non-Haag-dual subalgebra (subsystem-symmetry abelian slice S = {(0,0), (1,0)}):
    # S subset S'' == S, yet S' has 8 elements (strictly larger than Ac of size 4!)
    S = {(0, 0), (1, 0)}
    Sp = commutant(S, all_ops)
    Spp = commutant(Sp, all_ops)
    Sppp = commutant(Spp, all_ops)
    assert S.issubset(Spp) and Spp == S and Sppp == Sp and len(Sp) == 8 > 4
    checks.append(f"subsys_slice:|S|={len(S)},|S'|={len(Sp)},S_triple==S_prime")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HAAG_DUALITY_COMMUTANT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
