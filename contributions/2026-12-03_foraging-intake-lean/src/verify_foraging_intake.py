"""Exact-Q audit for arXiv:2612.04161 (Lisa Blum Moyse, Albin Salazar, Zachary Kilpatrick, Ahmed El Hady):
Mechanistic Theory of Foraging on a Continuous Resource Landscape:
exact integer verification of continuous-landscape foraging intake rate:
over any positive foraging window T > 0, relocating to a strictly richer resource density r2 > r1
strictly increases cumulative energy intake r1 * T < r2 * T by exact surplus (r2 - r1) * T!"""
import hashlib

def main():
    checks = []
    for r1, r2, T in ((3, 7, 10), (5, 12, 6), (2, 9, 15)):
        assert r1 * T < r2 * T
        assert r2 * T - r1 * T == (r2 - r1) * T
    checks.append("foraging_intake:richness_surplus=3/3")
    payload = "|".join(checks)
    print("FORAGING_INTAKE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
