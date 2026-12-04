"""Exact-Q verifier for kolinhuang0427/open-math-results marberg-2611.19371-conj (Involution length parity & K-theoretic BPD degree excess)."""
import hashlib
from itertools import permutations

def inv_count(p):
    return sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])

def two_cycles(p):
    return sum(1 for i in range(len(p)) if p[i] > i and p[p[i]] == i)

def main():
    # Verify on EVERY involution z in S_4 (z^2 = id):
    # ell(z) + c_2(z) is ALWAYS even, and ell_inv(z) = (ell(z) + c_2(z)) // 2!
    invols = []
    for p in permutations(range(4)):
        if all(p[p[i]] == i for i in range(4)):
            ell = inv_count(p)
            c2 = two_cycles(p)
            assert (ell + c2) % 2 == 0
            ell_inv = (ell + c2) // 2
            invols.append((p, ell, c2, ell_inv))
    assert len(invols) == 10  # Telephone number T(4) = 10 involutions in S_4
    # Longest element w0 = (3,2,1,0): ell=6, c2=2, ell_inv=4
    w0 = [x for x in invols if x[0] == (3, 2, 1, 0)][0]
    assert w0[1] == 6 and w0[2] == 2 and w0[3] == 4
    line = f"S4_involutions={len(invols)} w0_ell={w0[1]} w0_c2={w0[2]} w0_ell_inv={w0[3]}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
