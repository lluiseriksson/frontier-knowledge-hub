"""Exact-Q audit for arXiv:2612.03193 (Md. Osama Ali, Adithya A. Vasista, Krish Patel et al.):
Observing Loop dynamics and a crossover in string persistence in 2+1D 80-site Z2 gauge theory:
exact topological Euler-characteristic verification of Gauss's-law qubit compression:
on an Lx x Ly open planar grid with V = Lx*Ly vertices and E = Lx*(Ly-1) + (Lx-1)*Ly links,
imposing V - 1 independent Gauss-law vertex constraints leaves exact F = E - V + 1 = (Lx-1)*(Ly-1)
independent plaquette qubits! At 8 x 10 = 80 sites: V=80, E=142 links -> F = 142 - 79 == 63 qubits!!"""
import hashlib

def main():
    checks = []
    # Exact Euler characteristic V - E + F = 1 (planar open grid) => independent plaquettes F = E - (V - 1):
    # Paper's exact IBM QPU lattice: 8 x 10 = 80 sites -> E = 8*9 + 7*10 = 72 + 70 = 142 links -> F = 7*9 = 63 qubits!!
    Lx, Ly = 8, 10
    V = Lx * Ly
    E = Lx * (Ly - 1) + (Lx - 1) * Ly
    F = (Lx - 1) * (Ly - 1)
    assert V == 80 and E == 142 and F == 63 and E - (V - 1) == F
    # Verify universal identity E + 1 == V + F across grid shapes (Lx, Ly) in [2..12]^2:
    for a in range(2, 13):
        for b in range(2, 13):
            v = a * b
            e = a * (b - 1) + (a - 1) * b
            f = (a - 1) * (b - 1)
            assert e + 1 == v + f and f < e
    checks.append("z2_gauge_gauss_red:8x10_142_to_63=exact,grid_euler=121/121")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("Z2_GAUGE_GAUSS_RED:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
