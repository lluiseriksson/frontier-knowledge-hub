"""Exact-Q verifier for 4D simple 3-Lie algebra A_4 antisymmetry, orthogonality & 1024-tuple Filippov Fundamental Identity (arXiv:2612.03345)."""
from fractions import Fraction
import hashlib

def levi_civita4(i, j, k, l):
    arr = [i, j, k, l]
    if len(set(arr)) < 4:
        return 0
    inv = sum(1 for a in range(4) for b in range(a + 1, 4) if arr[a] > arr[b])
    return 1 if inv % 2 == 0 else -1

def bracket3(x, y, z):
    out = [Fraction(0)] * 4
    for l in range(4):
        s = Fraction(0)
        for i in range(4):
            for j in range(4):
                for k in range(4):
                    eps = levi_civita4(i, j, k, l)
                    if eps != 0:
                        s += eps * x[i] * y[j] * z[k]
        out[l] = s
    return out

def main():
    lines = []
    ok = True

    # Basis vectors of simple 3-Lie algebra A_4
    e = [[Fraction(1 if i == j else 0) for j in range(4)] for i in range(4)]

    # 1. Exhaustive 4^5 = 1024 basis verification of Filippov Fundamental Identity:
    # [x, y, [u, v, w]] == [[x, y, u], v, w] + [u, [x, y, v], w] + [u, v, [x, y, w]]
    fi_pass = 0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    for f in range(4):
                        lhs = bracket3(e[a], e[b], bracket3(e[c], e[d], e[f]))
                        r1 = bracket3(bracket3(e[a], e[b], e[c]), e[d], e[f])
                        r2 = bracket3(e[c], bracket3(e[a], e[b], e[d]), e[f])
                        r3 = bracket3(e[c], e[d], bracket3(e[a], e[b], e[f]))
                        rhs = [r1[t] + r2[t] + r3[t] for t in range(4)]
                        if lhs == rhs:
                            fi_pass += 1
    fi_ok = (fi_pass == 1024)
    ok &= fi_ok
    lines.append(f"filippov_A4_fundamental_identity_1024={fi_pass}/1024 ok={fi_ok}")

    # 2. General rational vectors: complete antisymmetry & orthogonality <[x,y,z], x> = 0
    x = [Fraction(1, 2), Fraction(-2, 3), Fraction(3, 5), Fraction(1)]
    y = [Fraction(-1, 3), Fraction(4, 5), Fraction(0), Fraction(2, 7)]
    z = [Fraction(3, 4), Fraction(1), Fraction(-5, 2), Fraction(-1, 3)]
    bxyz = bracket3(x, y, z)
    byxz = bracket3(y, x, z)
    bxzy = bracket3(x, z, y)
    anti_ok = all(bxyz[i] == -byxz[i] and bxyz[i] == -bxzy[i] for i in range(4))
    orth_ok = all(sum(bxyz[i] * v[i] for i in range(4)) == 0 for v in [x, y, z])
    ok &= (anti_ok and orth_ok)
    lines.append(f"general_rational_3bracket: antisym={anti_ok} orthogonal={orth_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
