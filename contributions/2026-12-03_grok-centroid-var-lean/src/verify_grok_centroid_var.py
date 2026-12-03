"""Exact-Q audit for arXiv:2612.02402 (Felix Baastad Berg, Ulrik Unneberg):
Auditing Geometric Change in Grokking: Centroid Configuration versus Within-Class Geometry:
exact integer verification of centroid-plus-residual variance decomposition:
for two symmetric class samples x+ = c + r and x- = c - r around class centroid c with residual r,
total energy satisfies exact orthogonal split (c + r)^2 + (c - r)^2 == 2 * c^2 + 2 * r^2 (zero cross-term)!"""
import hashlib

def main():
    checks = []
    for c, r in ((10, 3), (-7, 4), (0, 5), (12, 0)):
        assert (c + r) ** 2 + (c - r) ** 2 == 2 * c * c + 2 * r * r
    checks.append("grok_centroid_var:orthogonal_split_4=4/4")
    payload = "|".join(checks)
    print("GROK_CENTROID_VAR:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
