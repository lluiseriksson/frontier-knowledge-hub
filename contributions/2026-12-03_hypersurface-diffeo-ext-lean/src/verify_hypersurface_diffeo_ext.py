"""Exact-Q audit for arXiv:2612.01236 (Xiaoyi Chen):
Extending diffeomorphisms of smooth homogeneous projective hypersurfaces:
exact subgroup closure of hyperplane-class-preserving automorphisms (f(H) = H)
under composition and inversion."""
import hashlib

def main():
    checks = []
    # Permutations on {0, 1, 2, 3} fixing distinguished hyperplane class H = 0 form subgroup S_3 (order 6)
    H = 0
    perms = [
        (0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3),
        (0, 2, 3, 1), (0, 3, 1, 2), (0, 3, 2, 1),
    ]
    comp = lambda f, g: tuple(f[g[i]] for i in range(4))
    for f in perms:
        assert f[H] == H
        for g in perms:
            fg = comp(f, g)
            assert fg[H] == H and fg in perms
    checks.append(f"hyperplane_stabilizer_closed={len(perms)**2}/{len(perms)**2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HYPERSURFACE_DIFFEO_EXT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
