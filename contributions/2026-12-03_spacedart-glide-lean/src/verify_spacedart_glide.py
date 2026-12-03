"""Exact-Q audit for arXiv:2612.01067 (Jacopo Sartori, Francesco Ghinamo, Marco Adam Tesi, Angelo Lerro, Alberto Congedi et al.):
Space Dart, a Delta-Wing Stratospheric Glider, for Entertainment, Education and Scientific Research:
exact integer verification of stratospheric unpowered glide range R = H * G (altitude H * glide ratio L/D):
for release altitude H > 0, improving aerodynamic lift-to-drag ratio G1 < G2 strictly extends horizontal
glide range H * G1 < H * G2 by exact extra reach H * (G2 - G1)!"""
import hashlib

def main():
    checks = []
    H = 30  # km stratospheric balloon release altitude
    for G1, G2 in ((8, 12), (10, 15), (6, 14)):
        assert H * G1 < H * G2
        assert H * G2 - H * G1 == H * (G2 - G1)
    checks.append("spacedart_glide:altitude_ld_range=3/3")
    payload = "|".join(checks)
    print("SPACEDART_GLIDE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
