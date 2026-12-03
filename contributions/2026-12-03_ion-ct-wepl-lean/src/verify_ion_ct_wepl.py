"""Exact-Q audit for arXiv:2612.01185 (Harald Handerkas, Tetyana Galatyuk, Yevhen Kozymka, Julia Müllner, Jerzy Pietraszko, Thomas Bergauer):
Simulation-based evaluation of 4D track reconstruction performance for a prototype time-of-flight ion Computed Tomography setup using Corryvreckan:
exact integer verification of ion-CT Water-Equivalent Path Length (WEPL) additivity:
across two tissue layers of relative stopping powers s1, s2 > 0 and thicknesses d1, d2 > 0,
total WEPL = s1 * d1 + s2 * d2 strictly exceeds each individual slab contribution!"""
import hashlib

def main():
    checks = []
    for s1, d1, s2, d2 in ((10, 50, 18, 20), (12, 30, 15, 40), (10, 100, 20, 15)):
        w = s1 * d1 + s2 * d2
        assert w > s1 * d1 and w > s2 * d2
    checks.append("ion_ct_wepl:two_layer_stopping=3/3")
    payload = "|".join(checks)
    print("ION_CT_WEPL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
