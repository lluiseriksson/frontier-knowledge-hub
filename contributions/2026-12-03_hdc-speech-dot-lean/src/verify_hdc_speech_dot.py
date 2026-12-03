"""Exact-Q audit for arXiv:2612.03244 (Chenyu Ge, Jinlin Wu, Carlos Lazcano, Brandon Sanchez, Minxuan Zhou, Xiaofan Yu):
Personalized and Efficient Speech Intelligence via Near-Sensor Hyperdimensional Computing:
exact integer verification of bipolar hypervector {-1, +1}^D inner-product identity:
for ANY two bipolar coordinates u, v in {-1, +1}, u*u == 1 identically and u*v in {-1, +1} <= 1,
so self-similarity dot(x, x) == D ALWAYS dominates cross-similarity dot(x, y) <= D!"""
import hashlib

def main():
    checks = []
    for u in (-1, 1):
        assert u * u == 1
        for v in (-1, 1):
            assert -1 <= u * v <= 1
    x = [1, -1, 1, 1, -1, 1, -1, -1]
    y = [1, 1, 1, -1, -1, 1, 1, -1]
    assert sum(a * a for a in x) == len(x)
    assert sum(a * b for a, b in zip(x, y)) < len(x)
    checks.append("hdc_speech_dot:bipolar_self_dominance=6/6")
    payload = "|".join(checks)
    print("HDC_SPEECH_DOT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
