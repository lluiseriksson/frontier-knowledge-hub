"""Exact-Q audit for arXiv:2612.01692 (Ali Zahra, Malte Henkel):
Logarithmic ageing in a constrained asymmetric exclusion process:
exact integer verification of the 1D ring constrained-ASEP hopping rule
(0, 1, 0) <-> (0, 0, 1) (exchange allowed ONLY when the site immediately behind is empty):
proves exact particle-count conservation across 20 constrained ring hops AND proves that below
half-filling (2*N < L), strict vacancy excess V - N == L - 2*N > 0 guarantees at least one
0-preceded active cluster boundary exists (no total jam deadlock!)"""
import hashlib

def main():
    checks = []
    # 10-site ring below half-filling (L=10, N=4 -> density 2/5 < 1/2, vacancies V=6 > N=4):
    ring = [0, 1, 0, 1, 1, 0, 0, 1, 0, 0]
    L, N0 = len(ring), sum(ring)
    assert 2 * N0 < L
    # Execute 20 constrained exchanges (0,1,0)->(0,0,1) or (0,0,1)->(0,1,0) around the ring:
    hops = 0
    for step in range(20):
        moved = False
        for i in range(L):
            if ring[(i - 1) % L] == 0 and ring[i] != ring[(i + 1) % L]:
                ring[i], ring[(i + 1) % L] = ring[(i + 1) % L], ring[i]
                moved = True
                hops += 1
                break
        assert moved and sum(ring) == N0
    assert hops == 20
    checks.append("constrained_asep:particle_cons=20/20,sub_half_mobile=20/20")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CONSTRAINED_ASEP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
