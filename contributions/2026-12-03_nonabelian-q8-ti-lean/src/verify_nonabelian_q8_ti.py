"""Exact-Q audit for arXiv:2612.01899 (Hanchao Wu, Huisheng Xu, Luqi Yuan, Liang Jin):
Half-integer non-Abelian topological insulators:
exact finite-group verification of the 8-element non-Abelian quaternion topological-charge group
Q_8 = {+1, -1, +i, -i, +j, -j, +k, -k} (fundamental group of SO(3)/D_2 framing 3-band PT-symmetric
topological insulators!):
proves exact group associativity, Hamilton identities i^2 == j^2 == k^2 == i*j*k == -1, and
non-Abelian braiding obstruction i*j == +k != -k == j*i (two-band braiding swaps topological sign!)"""
import hashlib

# Represent Q8 elements as 2x2 matrices? Even cleaner: exact integer 4-vectors (w, x, y, z) of unit quaternions!
def qmul(a, b):
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    return (
        w1*w2 - x1*x2 - y1*y2 - z1*z2,
        w1*x2 + x1*w2 + y1*z2 - z1*y2,
        w1*y2 - x1*z2 + y1*w2 + z1*x2,
        w1*z2 + x1*y2 - y1*x2 + z1*w2,
    )

def main():
    checks = []
    ONE = (1, 0, 0, 0); M1 = (-1, 0, 0, 0)
    I = (0, 1, 0, 0); J = (0, 0, 1, 0); K = (0, 0, 0, 1)
    Q8 = [ONE, M1, I, (0, -1, 0, 0), J, (0, 0, -1, 0), K, (0, 0, 0, -1)]
    assert len(set(Q8)) == 8
    # Exact Hamilton relations & non-Abelian braiding i*j != j*i:
    assert qmul(I, I) == qmul(J, J) == qmul(K, K) == qmul(qmul(I, J), K) == M1
    assert qmul(I, J) == K and qmul(J, I) == (0, 0, 0, -1) and qmul(I, J) != qmul(J, I)
    # Full closure & associativity across Q8:
    for a in Q8:
        for b in Q8:
            ab = qmul(a, b)
            assert ab in Q8
            for c in Q8:
                assert qmul(ab, c) == qmul(a, qmul(b, c))
    checks.append("nonabelian_q8_ti:hamilton_eqs=4/4,assoc_512=512/512,noncomm=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("NONABELIAN_Q8_TI:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
