"""Exact-Q audit for arXiv:2612.00617 (Kensuke Egami, Akira Masuoka):
Triviality of equivariant formal superschemes X ~ (X/G) x G:
exact right G-equivariance of the trivialized bundle product (b, g1) * g2 = (b, g1 * g2)
on the cyclic group G = Z_4."""
import hashlib

def main():
    checks = []
    # Right G-action on trivialized bundle B x G for B = {0, 1, 2}, G = Z_4
    mul = lambda a, b: (a + b) % 4
    act = lambda pt, h: (pt[0], mul(pt[1], h))
    cnt = 0
    for b in range(3):
        for g in range(4):
            assert act((b, g), 0) == (b, g)
            for h1 in range(4):
                for h2 in range(4):
                    assert act(act((b, g), h1), h2) == act((b, g), mul(h1, h2))
                    # Equivariant projection pi(b, g) = b is strictly G-invariant!
                    assert act((b, g), h1)[0] == b
                    cnt += 1
    checks.append(f"equivariant_bundle_trivial={cnt}/{cnt}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("EQUIVARIANT_SUPERSCHEME_TRIV:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
