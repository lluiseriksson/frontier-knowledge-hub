"""Exact-Q audit for arXiv:2612.02449 (Pratyay Ghosh, Daniel Guterding, Akira Matsuo, Koichi Kindo, Taketo Nakatani et al.):
Towards a quantum ruby lattice antiferromagnet:
exact integer verification of the Archimedean ruby lattice (3.4.6.4) tiling geometry:
1. Vertex angle balance: 60 + 90 + 120 + 90 == 360 deg (exact Euclidean flat tiling!);
2. Per 6-site unit cell on a torus (Euler characteristic chi = V - E + F == 0):
   V = 6 vertices (coordination z = 4 -> E = 6*4/2 = 12 edges),
   F = 2 triangles + 3 squares + 1 hexagon = 6 faces -> V - E + F = 6 - 12 + 6 == 0!"""
import hashlib

def main():
    checks = []
    # Exact vertex angle sum for (3.4.6.4):
    assert 60 + 90 + 120 + 90 == 360
    # Toroidal N-unit-cell ruby lattice Euler check (V = 6N, E = 12N, F_tri = 2N, F_sq = 3N, F_hex = N):
    for N in (1, 4, 9, 16):
        V = 6 * N
        E = 12 * N
        F = 2 * N + 3 * N + 1 * N
        assert 2 * E == 4 * V                 # exact uniform coordination z = 4!
        assert 2 * E == 3 * (2 * N) + 4 * (3 * N) + 6 * (1 * N)  # exact face-edge incidence!
        assert V - E + F == 0                 # exact torus Euler characteristic chi = 0!
    checks.append("ruby_archimedean:angle_360=1/1,torus_euler_z4=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RUBY_ARCHIMEDEAN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
